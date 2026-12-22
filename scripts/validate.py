#!/usr/bin/env python3
"""
Validate Decision Prism repository integrity & SSOT invariants:
  - data/prism_data.json schema, unique IDs, chronological papers, valid https:// URLs, exact meta.stats parity
  - data/upstream/ pinned manifest & snapshots exist
  - Both Excel workbooks (EN & ZH): 12 sheets, live Dashboard formulas with safe row ranges, zero empty tables
  - All standalone SVG files: valid XML, viewBox, zero stale snapshot dates
  - Snapshot date alignment across prism_data.json, CITATION.cff, EVIDENCE.md, index.html, README.md, README.zh-CN.md, CHANGELOG.md
  - All relative local links in Markdown & HTML resolve cleanly
  - JavaScript syntax check (`node --check assets/app.js` if node is available)
  - Reusable AI update skill (.github/skills/decision-prism-update/SKILL.md + references/update-checklist.md)
"""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import openpyxl

ROOT = Path(__file__).resolve().parent.parent
errors = []


def check(cond: bool, msg: str):
    if not cond:
        errors.append(msg)
        print(f"[FAIL] {msg}")
    else:
        print(f"[ OK ] {msg}")


# 1. Check upstream pinned snapshots
for up in ("manifest.json", "text_index_snapshot.json", "vision_index_snapshot.json", "awesome_snapshot.json"):
    check((ROOT / "data" / "upstream" / up).exists(), f"Upstream snapshot exists: data/upstream/{up}")

# 2. Check canonical JSON & exact SSOT stats parity
jpath = ROOT / "data" / "prism_data.json"
data = json.loads(jpath.read_text(encoding="utf-8"))
meta = data["meta"]
snap = meta["snapshot_date"]
st = meta["stats"]

check(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", snap)), f"Valid snapshot_date format ({snap})")
check(len(data["families"]) == 8, f"8 canonical families present ({len(data['families'])})")
check(st["di_text_models"] == data["decision_index_text"]["total_models"], f"stats.di_text_models matches ({st['di_text_models']})")
check(st["di_vision_models"] == data["decision_index_vision"]["total_models"], f"stats.di_vision_models matches ({st['di_vision_models']})")
check(st["top_text_model"] == data["decision_index_text"]["rows"][0]["name"], f"stats.top_text_model matches live #1 ({st['top_text_model']})")
check(st["top_vision_model"] == data["decision_index_vision"]["rows"][0]["name"], f"stats.top_vision_model matches live Vision #1 ({st['top_vision_model']})")
check(st["hosted_apis"] == len(data["hosted_apis"]) and len(data["hosted_apis"]) >= 18, f"Hosted APIs parity ({len(data['hosted_apis'])})")
check(st["deep_open_models"] == len(data["open_models"]) and len(data["open_models"]) >= 40, f"Deep open models parity ({len(data['open_models'])})")
check(st["inference_techniques"] == len(data["inference_techniques"]) and len(data["inference_techniques"]) >= 14, f"Inference techniques parity ({len(data['inference_techniques'])})")
check(st["papers_curated"] == len(data["papers"]) and len(data["papers"]) >= 48, f"Curated papers parity ({len(data['papers'])})")
aw_counted = sum(s["count"] for s in data["ecosystem_sections"])
check(st["awesome_total"] == aw_counted and aw_counted >= 320, f"Ecosystem count parity ({aw_counted})")
check(len(data["decision_index_text"]["rows"]) >= 85, f"DI text rows >= 85 ({len(data['decision_index_text']['rows'])})")
check(len(data["decision_index_vision"]["rows"]) == st["di_vision_models"], f"Vision DI rows match total ({len(data['decision_index_vision']['rows'])})")
check(len(data["trends"]) == 12, f"12 falsifiable trends present ({len(data['trends'])})")

# Verify unique paper IDs, chronological paper order, and primary https:// URLs
paper_ids = [p["id"] for p in data["papers"]]
check(len(paper_ids) == len(set(paper_ids)), "Paper IDs are unique")
paper_dates = [p["date"] for p in data["papers"]]
check(paper_dates == sorted(paper_dates), "Papers are sorted chronologically")

bad_urls = []
for sec_key in ("hosted_apis", "open_models", "inference_techniques", "papers", "timeline"):
    for item in data[sec_key]:
        u = item.get("url", "")
        if not (isinstance(u, str) and u.startswith("https://")):
            bad_urls.append((sec_key, item.get("name") or item.get("title") or item.get("id"), u))
check(not bad_urls, f"All primary URLs start with https:// (violations: {len(bad_urls)})")

# 3. Check both Excel workbooks & live formula range coverage
for fname in ("Decision_Prism_Landscape_EN.xlsx", "Decision_Prism_Landscape_ZH.xlsx"):
    xpath = ROOT / "data" / fname
    check(xpath.exists(), f"Excel exists: {fname}")
    wb = openpyxl.load_workbook(xpath, data_only=False)
    check(len(wb.sheetnames) == 12, f"{fname} has 12 sheets")
    dash = wb[wb.sheetnames[1]]
    formulas = []
    for r in range(5, 22):
        val = dash.cell(row=r, column=2).value
        if isinstance(val, str) and val.startswith("="):
            formulas.append(val)
            m = re.search(r"'([^']+)'![A-Z]+(\d+):[A-Z]+(\d+)", val)
            if m:
                target_sheet, _, end_row = m.group(1), int(m.group(2)), int(m.group(3))
                check(target_sheet in wb.sheetnames, f"{fname} formula references valid sheet: {target_sheet}")
                if target_sheet in wb.sheetnames:
                    actual_rows = wb[target_sheet].max_row
                    check(actual_rows <= end_row, f"{fname}::{target_sheet} rows ({actual_rows}) fit formula range (<= {end_row})")
    check(len(formulas) >= 12, f"{fname} Dashboard has {len(formulas)} live Excel formulas")
    for sname in wb.sheetnames:
        ws = wb[sname]
        check(ws.max_row >= 6, f"{fname}::{sname} populated ({ws.max_row} rows)")

# 4. Check all SVGs parse cleanly as XML & match snapshot date where stamped
expected_svgs = [
    "prism-mark.svg", "hero-prism.en.svg", "hero-prism.zh.svg",
    "architecture-plates.svg", "workflow-flowchart.svg",
    "evolution-swimlanes.svg", "family-tree.svg", "trajectory-pareto.svg"
]
for s in expected_svgs:
    sp = ROOT / "assets" / s
    check(sp.exists(), f"SVG exists: assets/{s}")
    try:
        tree = ET.parse(sp)
        root = tree.getroot()
        check(root.tag.endswith("svg") and "viewBox" in root.attrib, f"SVG valid XML with viewBox: {s}")
    except Exception as e:
        check(False, f"SVG parse error in {s}: {e}")

for stamped in ("hero-prism.en.svg", "hero-prism.zh.svg", "trajectory-pareto.svg"):
    svg_txt = (ROOT / "assets" / stamped).read_text(encoding="utf-8")
    check(snap in svg_txt, f"SVG {stamped} carries current snapshot_date ({snap})")

tp_svg = (ROOT / "assets" / "trajectory-pareto.svg").read_text(encoding="utf-8")
jev_ref_name = data["decision_index_text"]["jev_reference"]["name"]
check(jev_ref_name in tp_svg, f"trajectory-pareto.svg plots live Jev reference ({jev_ref_name})")
check(st["top_text_model"].split(" (")[0] in tp_svg, f"trajectory-pareto.svg plots live Text #1 ({st['top_text_model']})")

# 5. Check snapshot date alignment across key docs & metadata
snap_files = [
    "README.md", "README.zh-CN.md", "EVIDENCE.md", "CITATION.cff",
    "CHANGELOG.md", "index.html",
    "docs/guide.en.md", "docs/guide.zh-CN.md",
    "docs/trends-2026-2027.en.md", "docs/trends-2026-2027.zh-CN.md",
]
for rel in snap_files:
    fp = ROOT / rel
    check(fp.exists(), f"File exists: {rel}")
    if fp.exists():
        txt = fp.read_text(encoding="utf-8")
        check(snap in txt or snap.replace("-", "--") in txt, f"{rel} references current snapshot {snap}")

# 6. Check relative links in Markdown & HTML
md_files = [
    "README.md", "README.zh-CN.md", "EVIDENCE.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "docs/guide.en.md", "docs/guide.zh-CN.md",
    "docs/trends-2026-2027.en.md", "docs/trends-2026-2027.zh-CN.md",
]
for rel in md_files:
    fp = ROOT / rel
    if not fp.exists():
        continue
    txt = fp.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#]+)", txt):
        if target.startswith(("http", "mailto:")):
            continue
        resolved = (fp.parent / target).resolve()
        check(resolved.exists(), f"Link {target} in {rel} resolves")

html_txt = (ROOT / "index.html").read_text(encoding="utf-8")
for attr in re.findall(r'(?:src|href)="([^"#]+)"', html_txt):
    if attr.startswith(("http", "mailto:")):
        continue
    resolved = (ROOT / attr).resolve()
    check(resolved.exists(), f"HTML asset/link {attr} resolves")

# 7. Check JavaScript syntax if node is installed
if shutil.which("node"):
    res = subprocess.run(["node", "--check", str(ROOT / "assets" / "app.js")], capture_output=True, text=True)
    check(res.returncode == 0, f"node --check assets/app.js passes{' (' + res.stderr.strip() + ')' if res.returncode else ''}")

# 8. Check reusable AI update skill presence & frontmatter
skill_md = ROOT / ".github" / "skills" / "decision-prism-update" / "SKILL.md"
skill_ref = ROOT / ".github" / "skills" / "decision-prism-update" / "references" / "update-checklist.md"
check(skill_md.exists(), "In-repo AI skill exists: .github/skills/decision-prism-update/SKILL.md")
check(skill_ref.exists(), "In-repo AI skill checklist exists: .github/skills/decision-prism-update/references/update-checklist.md")
if skill_md.exists():
    stxt = skill_md.read_text(encoding="utf-8")
    check(stxt.startswith("---\n") and "name: decision-prism-update" in stxt and "description:" in stxt, "SKILL.md has valid YAML frontmatter")

if errors:
    print(f"\nFAILED with {len(errors)} error(s).")
    sys.exit(1)
print("\nALL CHECKS PASSED!")
