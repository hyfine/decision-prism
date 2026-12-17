---
name: decision-prism-update
description: Autonomously update and refactor the Decision Prism repository (hyfine/decision-prism). Use when asked to run a daily/periodic Decision Models (System One models) update, fetch the latest Jev Decision Index Text/Vision leaderboards, awesome-decision-models catalog, Artificial Analysis Decision Index, system-one-models.com/new/ entries, arXiv papers, or hosted/open-weight releases since snapshot_date, audit and refactor the repository, or rebuild all bilingual Excel workbooks, SVGs, docs, and interactive observatory artifacts.
---

# Decision Prism — Autonomous Update & Refactor Skill

## Overview

End-to-end autonomous maintenance workflow for **Decision Prism** (`hyfine/decision-prism`): refresh pinned live upstream snapshots (`Jev Decision Index` Text & Vision on Hugging Face Spaces, `AnotiaWang/awesome-decision-models`), discover newly published System One / Decision Model papers on arXiv, new open-weight checkpoints on Hugging Face / GitHub, and new commercial API announcements (`Google Gemini Decision`, `OpenAI Decisions`, `Microsoft Decision`, `TypeSafe Jev`, `Liquid AI`, `Perplexity Decider`, `Cloudflare Clef`, `NVIDIA Nemotron Decision`, `Artificial Analysis Decision Index`) since `SNAPSHOT_DATE`; apply strictly evidence-graded (`E1`–`E3`/`H`/`U`) bilingual (EN + 简体中文) SSOT updates; holistically audit and surgically refactor scripts, SVGs, Excel workbooks, UI, and CI; deterministically rebuild every artifact; and pass all validation gates before committing and pushing.

## When to Use

- User asks to update `decision-prism` ("日常更新 decision-prism", "自动更新决策模型仓库", "检索最新 decision models paper 和 repo", "update decision prism", `/decision-prism-update`).
- User asks to sync the latest **Jev Decision Index** Text/Vision leaderboards, **Artificial Analysis Decision Index**, **awesome-decision-models**, or newly released hosted/open-weight decision models.
- User asks to globally review and refactor the build pipeline (`scripts/`), bilingual Excel generators, standalone SVGs, interactive web observatory (`index.html` / `assets/app.js` / `assets/style.css`), docs, or CI workflow.

## Operating Modes

1. **Full Update + Refactor (default):** Run Phases 0 through 5 end-to-end.
2. **Leaderboard & Ecosystem Refresh Only:** Run `python3 scripts/fetch_upstream.py`, bump `SNAPSHOT_DATE` and pinned commits/counts, rebuild via `python3 scripts/build_all.py`, and commit.
3. **Audit & Refactor Only:** Skip web discovery; run Phase 4 + Phase 5.

## Mandatory Epistemic Guardrails

Never violate these rules (see `EVIDENCE.md` and `references/update-checklist.md`):

1. **Primary sources only (`https://`).** Every paper must link directly to arXiv (`https://arxiv.org/abs/...`), OpenReview, or publisher DOI — fetch the abstract page to verify exact title, first author, and submission date before adding. Every model/API must link to official docs, Hugging Face repo, or GitHub repo.
2. **Honest evidence grading (`E1`–`E3` / `H` / `U`).**
   - `E1`: Local source code, config JSON, safetensors manifest, or executed CPU check.
   - `E2`: Official paper, model card, vendor blog, or API docs.
   - `E3`: Independent third-party leaderboard or audit (`Decision Index 0.4.1`, `AA DI v2.1`, empirical audit papers).
   - `H`: Black-box probing hypothesis — never promote to confirmed closed-source internal architecture.
   - `U`: Undisclosed or unverified — leave explicitly marked `U` rather than guessing.
3. **Strict leaderboard version discipline.** Never silently mix `Decision Index 0.3.2` (20% public) with `0.4.1` (100% private Full = `0.60 × Private Same + 0.40 × Private New`). Always note large Public vs. Private gaps and explicit uncalibrated-score warnings (e.g., NVIDIA Nemotron-3.5-Decision-8B card).
4. **No fabricated benchmarks or local GPU re-runs.** Attribute every score, ECE, and latency directly to its pinned upstream snapshot or primary paper.
5. **Zero shell-expansion corruption.** Always use single-quoted heredocs (`python3 - <<'EOF'`) or structured file edit tools.

## Workflow

### Phase 0 · Baseline Inspection

1. Check `git status`, recent `git log --oneline -n 5`, and read `SNAPSHOT_DATE` from `scripts/build_data.py` and `data/upstream/manifest.json`.
2. Determine today's date (`YYYY-MM-DD`) and delta window (`old SNAPSHOT_DATE` → `today`).
3. Run baseline offline check:
   ```bash
   python3 scripts/validate.py
   ```

### Phase 1 · Autonomous Multi-Track Discovery (`old SNAPSHOT_DATE` → `today`)

Run live upstream refresh and parallel web/API discovery across five tracks:

1. **Live Upstream Snapshots:** Run:
   ```bash
   python3 scripts/fetch_upstream.py
   ```
   Diff `data/upstream/manifest.json`, `text_index_snapshot.json`, `vision_index_snapshot.json`, and `awesome_snapshot.json` against `git diff` to see exact newly added text/vision models, ranking shifts, and awesome-list entries.
2. **Newly Added Aggregator:** Fetch `https://system-one-models.com/new/` and inspect entries committed after the previous snapshot date.
3. **arXiv Frontier Papers:** Search arXiv for newly submitted papers on `"decision models"`, `"System One"`, `"Jev"`, `"RLCD"`, `"prefill time scaling"`, `"calibration"`, `"conformal"`, `"abstention"`, and `"Decision Index"`. Verify exact title, author list, and date via `https://arxiv.org/abs/<id>`.
4. **Major Vendors & Artificial Analysis:** Check official release blogs/docs for Google (`Gemini Decision`), OpenAI (`Decisions API`), Microsoft (`Microsoft-Decision`), TypeSafe AI (`Jev`), Liquid AI (`d1`), Perplexity (`pplx-decider`), Cloudflare (`Clef`), NVIDIA (`Nemotron Decision`), Base Labs (`Bison/Mammoth/Elephant`), and `https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index`.
5. **Hugging Face & GitHub Open Models:** Verify exact SPDX license, base model, likes/downloads, and model card caveats via `https://huggingface.co/api/models/<org>/<repo>` and `gh api repos/<owner>/<repo>`.

### Phase 2 · SSOT Bilingual Data Layer Update (`scripts/build_data.py`)

Consult `references/update-checklist.md` for exact schemas:

1. Bump `SNAPSHOT_DATE = "YYYY-MM-DD"` (and `aa_snapshot_date` if AA updated) in `scripts/build_data.py`.
2. Update `NOTABLE_ENGINES` in `scripts/fetch_upstream.py` if a high-profile open model ranks outside the top 85 on Decision Index Text (then re-run `python3 scripts/fetch_upstream.py`).
3. Update curated bilingual sections in `scripts/build_data.py`:
   - `hosted_apis`: new commercial endpoints, pricing changes, GA status, or benchmark updates.
   - `open_models`: landmark open-weight releases with verified `family` (`F1`–`F8`), license, caveats, and `evidence` grade.
   - `inference_techniques`: new training-free readouts, prefill-scaling, debiasing, or abstention methods.
   - `papers`: append verified papers (auto-sorted chronologically and sequentially numbered `P01..Pnn` by `build_data.py`).
   - `timeline` & `sota_trajectory`: add major milestones and update SOTA curve if a new #1 surpasses `top_text_score`.
   - `aa_highlights` & `trends`: refresh AA v2.1 highlights and update evidence clauses in `T01`–`T12` (preserve explicit falsifiers).

### Phase 3 · Docs, Metadata & Visuals Alignment

Update synchronized snapshot dates, tables, and highlights across:

1. `CITATION.cff` (`version: "YYYY.MM.DD"` & `date-released: "YYYY-MM-DD"`).
2. `EVIDENCE.md` (pinned commit SHAs, timestamps, model counts, and newly verified sources).
3. `CHANGELOG.md` (prepend concise dated release entry).
4. `README.md` & `README.zh-CN.md` (snapshot badge, leaderboard/API/research highlights, and repo layout if changed).
5. `docs/guide.en.md`, `docs/guide.zh-CN.md`, `docs/trends-2026-2027.en.md`, `docs/trends-2026-2027.zh-CN.md`.
6. `index.html` (static fallback snapshot date & pool counts for pre-JS/SEO parity).
7. `scripts/build_svgs.py` (`build_swimlanes`, `build_family_tree`, `build_trajectory_pareto` milestone nodes if major new models/methods landed — verify zero label overlap).

### Phase 4 · Global Repo Audit & Surgical Refactoring

Inspect the entire repository with the eye of a principal open-source maintainer:

- **Zero Hardcoded Paths or Drift:** Confirm every script uses `Path(__file__).resolve().parent.parent`, zero `/tmp` dependencies remain, and `assets/app.js` interpolates counts/dates from `DATA.meta`.
- **Observatory UX & Accessibility:** Check Light/Dark contrast, EN/中文 parity, zero external CDN dependencies, interactive Lab / sorting / search / CSV export behavior, and clean mobile responsiveness.
- **Excel & SVG Quality:** Confirm Excel Dashboard formulas cover every row with generous headroom and zero broken sheet references; confirm SVGs parse as valid XML with crisp layout.
- **Validation & CI Hardening:** Add permanent assertions in `scripts/validate.py` whenever a new invariant or edge case is discovered. Keep `.github/workflows/ci.yml` passing cleanly.

### Phase 5 · Deterministic Build, Verification, Commit & Push

Run the full verification suite — **never commit or push until every command passes with 0 errors**:

```bash
python3 scripts/build_all.py
node --check assets/app.js
```

Optionally smoke-test the live observatory locally:
```bash
python3 -m http.server 8787
# Verify http://127.0.0.1:8787/ loads data/prism_data.json with 0 console errors
```

Check `git status` and `git diff --stat` to ensure no temporary files or secrets are staged, then commit and push to `origin main`:

```bash
git add -A
git commit -m "chore(decision-prism): update snapshot to YYYY-MM-DD (brief highlight)"
git push origin main
```

Report a concise summary of:
- Newly added papers, hosted APIs, open models, and leaderboard/ecosystem deltas (with primary URLs)
- Refactorings and UX/CI improvements applied
- Exact verification outputs (`build_all.py`, `validate.py`, `node --check`)
- Pushed commit hash
