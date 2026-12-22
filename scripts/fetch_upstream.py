#!/usr/bin/env python3
"""
Fetch live upstream snapshots for Decision Prism and write compact,
deterministic offline-reproducible snapshots under data/upstream/:

  1. data/upstream/text_index_snapshot.json   — Jev Decision Index Text (HF Space)
  2. data/upstream/vision_index_snapshot.json — Jev Decision Index Vision (HF Space)
  3. data/upstream/awesome_snapshot.json      — AnotiaWang/awesome-decision-models README
  4. data/upstream/manifest.json              — Pinned upstream commits & UTC timestamps

Zero third-party dependencies (Python 3.10+ stdlib only).
"""
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_DIR = ROOT / "data" / "upstream"

HF_SPACE_COMMITS = "https://huggingface.co/api/spaces/multimodalart/jev-decision-index/commits/main?limit=1"
HF_TEXT_JSON = "https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/main/data/index.json"
HF_VISION_JSON = "https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/main/data/vision.json"
AWESOME_COMMITS = "https://api.github.com/repos/AnotiaWang/awesome-decision-models/commits?per_page=1"
AWESOME_README = "https://raw.githubusercontent.com/AnotiaWang/awesome-decision-models/main/README.md"

NOTABLE_ENGINES = {
    "vllm-sr-d3", "vllm-sr-d3-ultra", "vllm-sr-d3-turbo-v11", "vllm-sr-d3-flash",
    "vllm-sr-d3-mini", "vllm-sr-d3-nano", "vllm-sr-d3-lite", "vllm-sr-d3-edge",
    "decider-31b", "linne-oak-1.0", "sieve-31b-v4", "bobcat-1.3",
    "pplx-decider-v1.3", "pplx-decider-v1.2", "pplx-decider-v1.1-27b", "pplx-decider-flash-v1.3",
    "kev-27b", "kev-9b-v2", "kev-4b-r10", "kev-0.8b-r15",
    "clef", "clef-2", "clef-flash", "clef-omni", "laya", "strands-decider-v2-31b",
    "darwin-27b-rsi-decision", "morj-1.0.1", "anyjev-l0-gemma-4-31b",
    "h2o-lightning-31b-v1.3.0", "h2o-lightning-e4b-v1.0.1", "nimble-v4-max-v4.1",
    "lemon-onion",  # NVIDIA Nemotron-3.5-Decision-8B
    "reax-1.5", "jev-1.14.0", "seligo2-31b", "h2o-lightning-27b-v2.0", "sleabhac",
    "gs1-9b", "gs1-4b", "gs1-2b", "gs1-0.8b",
    "vlx-decide-1.0-2b", "elephant-1-baselabs",
}


def fetch_text(url: str, timeout: int = 45) -> str:
    headers = {
        "User-Agent": "decision-prism-updater/2.0",
        "Accept": "application/json, text/plain, */*",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_github_json(api_path: str) -> dict | list:
    url = f"https://api.github.com/{api_path.lstrip('/')}"
    try:
        return json.loads(fetch_text(url))
    except Exception:
        if shutil.which("gh"):
            out = subprocess.check_output(["gh", "api", api_path], text=True, timeout=30)
            return json.loads(out)
        raise


def fmt_params(p) -> str:
    if not p:
        return "Undisclosed"
    if p >= 1e9:
        return f"{p / 1e9:.2f}B"
    if p >= 1e6:
        return f"{p / 1e6:.1f}M"
    return str(p)


def build_text_snapshot(idx: dict, commit_sha: str, commit_date: str) -> dict:
    models = idx.get("models", [])
    ranked = [m for m in models if (m.get("scores") or {}).get("balanced_skill") is not None]
    ranked.sort(key=lambda m: m["scores"]["balanced_skill"], reverse=True)

    jev = idx.get("jev") or {}
    jev_sc = jev.get("scores") or {}
    jev_lat = jev.get("latency") or {}
    jev_cal = jev.get("calibration") or {}
    jev_row = {
        "rank": None,
        "is_reference": True,
        "engine": (idx.get("suite") or {}).get("jev_version", "jev-1.14.0"),
        "name": jev.get("name", "Jev 1.14"),
        "org": "TypeSafe AI",
        "full_score": round(jev_sc["balanced_skill"], 2) if jev_sc.get("balanced_skill") is not None else None,
        "public_score": round(jev_sc["public_skill"], 2) if jev_sc.get("public_skill") is not None else None,
        "raw_score": round(jev_sc["balanced_raw"], 2) if jev_sc.get("balanced_raw") is not None else None,
        "ece_pct": round(jev_cal["ece"] * 100, 2) if jev_cal.get("ece") is not None else None,
        "brier": round(jev_cal["brier"], 4) if jev_cal.get("brier") is not None else None,
        "median_ms": round(jev_lat["median"], 1) if jev_lat.get("median") is not None else None,
        "p95_ms": round(jev_lat["p95"], 1) if jev_lat.get("p95") is not None else None,
        "kind": "hosted API",
        "technique": "undisclosed (hosted)",
        "base_model": "Undisclosed",
        "served_params": None,
        "params_label": "Undisclosed",
        "url": "https://docs.typesafe.ai/models",
        "note": "Hosted API reference row (network RTT latency, not local GPU wall time).",
    }

    rows = []
    seen = set()
    for i, m in enumerate(ranked, 1):
        eng = m.get("engine", "")
        name_l = (m.get("name") or "").lower()
        if (
            i <= 85
            or eng in NOTABLE_ENGINES
            or any(k in eng.lower() or k in name_l for k in ("laya", "kev-", "clef", "d3-", "jev-", "nemotron-3.5-decision", "gs1", "vlx-decide"))
        ):
            if eng in seen:
                continue
            seen.add(eng)
            meta = m.get("meta") or {}
            sc = m.get("scores") or {}
            cal = m.get("calibration") or {}
            lat = m.get("latency") or {}
            org_obj = meta.get("org")
            org = org_obj.get("name") if isinstance(org_obj, dict) else (org_obj or "Community")
            sp = meta.get("served_params")
            rows.append({
                "rank": i,
                "is_reference": False,
                "engine": eng,
                "name": m.get("name"),
                "org": org,
                "full_score": round(sc["balanced_skill"], 2) if sc.get("balanced_skill") is not None else None,
                "public_score": round(sc["public_skill"], 2) if sc.get("public_skill") is not None else None,
                "raw_score": round(sc["balanced_raw"], 2) if sc.get("balanced_raw") is not None else None,
                "ece_pct": round(cal["ece"] * 100, 2) if cal.get("ece") is not None else None,
                "brier": round(cal["brier"], 4) if cal.get("brier") is not None else None,
                "median_ms": round(lat["median"], 1) if lat.get("median") is not None else None,
                "p95_ms": round(lat["p95"], 1) if lat.get("p95") is not None else None,
                "kind": meta.get("kind") or "unknown",
                "technique": meta.get("technique_name") or meta.get("technique") or "unknown",
                "base_model": meta.get("base_model") or "Multi / Undisclosed",
                "served_params": sp,
                "params_label": fmt_params(sp),
                "url": meta.get("model_url") or meta.get("code_url") or meta.get("base_url") or "https://huggingface.co/spaces/multimodalart/jev-decision-index",
            })

    all_scores = [m["scores"]["balanced_skill"] for m in ranked]
    base_counts = Counter((m.get("meta") or {}).get("base_model") or "Other/Multi" for m in models).most_common(10)
    kind_counts = Counter((m.get("meta") or {}).get("kind") or "unknown" for m in models).most_common(10)
    tech_counts = Counter((m.get("meta") or {}).get("technique_name") or (m.get("meta") or {}).get("technique") or "unknown" for m in models).most_common(10)
    suite = idx.get("suite") or {}

    return {
        "edition": suite.get("label", "Decision Index 0.4.1"),
        "commit": commit_sha,
        "snapshot_utc": commit_date,
        "total_models": len(models),
        "requests": suite.get("requests", 110201),
        "panel_benchmarks": suite.get("panel", 37),
        "formula": "0.60 × Private Same-Skills + 0.40 × Private New-Domains (equated to public scale via untuned stock models; public benchmarks shown alongside with 0% weight in Full).",
        "hardware": suite.get("hardware", "1 x NVIDIA RTX PRO 6000"),
        "median_score": round(sorted(all_scores)[len(all_scores) // 2], 2),
        "top_score": round(all_scores[0], 2),
        "top_model": ranked[0].get("name") if ranked else "",
        "jev_reference": jev_row,
        "base_distribution": [{"base": k, "count": v} for k, v in base_counts],
        "kind_distribution": [{"kind": k, "count": v} for k, v in kind_counts],
        "technique_distribution": [{"technique": k, "count": v} for k, v in tech_counts],
        "rows": rows,
    }


def build_vision_snapshot(vis: dict) -> dict:
    entrants = vis.get("entrants") or []
    entrants_sorted = sorted(entrants, key=lambda x: x.get("full") if x.get("full") is not None else -1, reverse=True)
    rows = []
    for i, e in enumerate(entrants_sorted, 1):
        org_obj = e.get("org")
        org = org_obj.get("name") if isinstance(org_obj, dict) else (org_obj or "Community")
        cal = e.get("cal") or {}
        ece = cal.get("ece") if isinstance(cal, dict) else None
        rows.append({
            "rank": i,
            "engine": e.get("engine"),
            "name": e.get("name"),
            "org": org,
            "full_score": round(e["full"], 2) if e.get("full") is not None else None,
            "public_score": round(e["pub"], 2) if e.get("pub") is not None else None,
            "private_score": round(e["priv"], 2) if e.get("priv") is not None else None,
            "ece_pct": round(ece * 100, 2) if ece is not None else None,
            "ms_row": round(e["ms_row"], 1) if e.get("ms_row") is not None else None,
            "kind": e.get("kind") or "unknown",
            "base_model": e.get("base") or "Undisclosed",
            "params_label": fmt_params(e.get("params")),
            "url": e.get("url") or "https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision",
            "caveat": e.get("caveat") or "",
        })
    return {
        "edition": f"Vision Decision Index {vis.get('edition', '0.4')}",
        "snapshot_utc": vis.get("generated_utc", ""),
        "total_models": len(rows),
        "top_score": rows[0]["full_score"] if rows else None,
        "top_model": rows[0]["name"] if rows else "",
        "rows": rows,
    }


def parse_awesome_readme(md_text: str) -> dict:
    sections = {}
    cur_sec = None
    cur_sub = ""
    for line in md_text.splitlines():
        m2 = re.match(r"^##\s+(.+)$", line)
        m3 = re.match(r"^###\s+(.+)$", line)
        if m2:
            cur_sec = m2.group(1).strip()
            sections.setdefault(cur_sec, [])
            cur_sub = ""
        elif m3 and cur_sec:
            cur_sub = m3.group(1).strip()
        elif cur_sec and re.match(r"^\s*-\s+\[([^\]]+)\]\((https?://[^)]+)\)", line):
            mi = re.match(r"^\s*-\s+\[([^\]]+)\]\((https?://[^)]+)\)\s*(?:[-–—:]\s*(.*))?$", line)
            if mi:
                sections[cur_sec].append({
                    "name": mi.group(1).strip(),
                    "url": mi.group(2).strip(),
                    "desc": (mi.group(3) or "").strip(),
                    "subsection": cur_sub,
                })
    return {k: v for k, v in sections.items() if v}


def main():
    UPSTREAM_DIR.mkdir(parents=True, exist_ok=True)
    fetched_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    print("1/3 Fetching HF Space multimodalart/jev-decision-index metadata & JSONs...")
    hf_commits = json.loads(fetch_text(HF_SPACE_COMMITS))
    hf_sha = hf_commits[0]["id"]
    hf_date = hf_commits[0]["date"].replace(".000Z", "Z")
    idx_raw = json.loads(fetch_text(HF_TEXT_JSON, timeout=60))
    vis_raw = json.loads(fetch_text(HF_VISION_JSON, timeout=45))
    text_snap = build_text_snapshot(idx_raw, hf_sha, hf_date)
    vis_snap = build_vision_snapshot(vis_raw)

    print("2/3 Fetching AnotiaWang/awesome-decision-models commit & README...")
    aw_commits = fetch_github_json("repos/AnotiaWang/awesome-decision-models/commits?per_page=1")
    aw_sha = aw_commits[0]["sha"]
    aw_date = aw_commits[0]["commit"]["committer"]["date"]
    aw_md = fetch_text(AWESOME_README)
    aw_parsed = parse_awesome_readme(aw_md)
    aw_total = sum(len(v) for v in aw_parsed.values())

    print("3/3 Writing compact snapshots under data/upstream/...")
    (UPSTREAM_DIR / "text_index_snapshot.json").write_text(
        json.dumps(text_snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (UPSTREAM_DIR / "vision_index_snapshot.json").write_text(
        json.dumps(vis_snap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (UPSTREAM_DIR / "awesome_snapshot.json").write_text(
        json.dumps(aw_parsed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    manifest = {
        "fetched_utc": fetched_utc,
        "decision_index_text": {
            "source": "https://huggingface.co/spaces/multimodalart/jev-decision-index",
            "edition": text_snap["edition"],
            "commit": hf_sha,
            "commit_short": hf_sha[:10],
            "snapshot_utc": hf_date,
            "total_models": text_snap["total_models"],
            "included_rows": len(text_snap["rows"]),
            "top_model": text_snap["top_model"],
            "top_score": text_snap["top_score"],
        },
        "decision_index_vision": {
            "source": "https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision",
            "edition": vis_snap["edition"],
            "snapshot_utc": vis_snap["snapshot_utc"],
            "total_models": vis_snap["total_models"],
            "top_model": vis_snap["top_model"],
            "top_score": vis_snap["top_score"],
        },
        "awesome_decision_models": {
            "source": "https://github.com/AnotiaWang/awesome-decision-models",
            "commit": aw_sha,
            "commit_short": aw_sha[:10],
            "snapshot_utc": aw_date,
            "sections": len(aw_parsed),
            "total_items": aw_total,
        },
    }
    (UPSTREAM_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
