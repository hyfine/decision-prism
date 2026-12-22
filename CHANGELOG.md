# Changelog · 更新日志

All notable snapshot updates and architectural refactors to **Decision Prism** are recorded here.

## [2026.12.22] — 2026-12-22

### Frontier Research, Model & Leaderboard Updates
- **Decision Index 0.4.1 (Text)** synced to HF Space commit `3c7e6c3ed7` (`2026-12-21`, Push 30): pool grew **383 → 406** evaluated text models; hosted reference upgraded to **`Jev 1.16`** (**66.25** Full, `+6.01` over `Jev 1.14` now ranked `#105`). **`Duumvir Decider (31B)`** leads at **`#1` (`74.31`)**, followed by newly released Apache-2.0 **`REAX 1.5`** at **`#2` (`74.03`, `2.06%` ECE, `62.0 ms` median — 2.5× faster than superseded `REAX 1.4`)**; **`Seligo2-31B`** (`#27`, Apache-2.0) and **`H2O Lightning 27B v2.0`** (`#32`) tie for best top-35 calibration at **`1.34%` ECE**.
- **Vision Decision Index 0.4** synced to `2026-12-21`: **104 → 107** models with a new **`#1` `JDI Decision 1.6 (27B)`** at **`78.39`** Full and **`0.99%` ECE** (first sub-1% ECE Vision leader), followed by Apache-2.0 **`sleabhac`** at `#2` (`77.08`) and `Piccolo 27B VL` at `#3` (`76.77`).
- **Hosted Commercial APIs (18 → 20) & AA Decision Index v2.1 (verified `2026-12-18`)**:
  - Updated **TypeSafe AI `Jev 1.16`** (`2026-12-16`, first 24-month guaranteed **LTSafe** release), **Fastino `GLiDE v1.3`** (**#1 unrounded AA at `79.14`**, `$142/1M` tasks — 5.5× cheaper than v1.2, backed by `arXiv:2611.26509`), **Google `Gemini Decision 2`** (`78.63` → tied displayed `79`, Brier `0.14`, `123 ms`/task, probability clamp removed), and **Liquid AI** deprecation boundaries (`d1.2` & `d1.3-ultra` active; legacy `d1/d1.1/d1-ultra` deprecated).
  - Added **Subquadratic `SubQ Snap 1.3`** (`#3` AA at **`76.9`**, `138 ms`, `393K` context via linear SSA) and **Nace `Drex Max v2`** (`$0.04/M`, `262K` ctx, official MCP & Claude Code/OpenCode/Pi command gates).
- **Curated Papers (48 → 58)**: Added 10 verified arXiv papers (`GLiDE` `2611.26509`, Physician-Validated Clinical Rubric Grading `2612.09244`, `DECIDE` Calls `2612.28106`, `One Model, Two Speeds` `2612.31084`, `JevRerank` `2612.33328`, `Is a Decision Model a Less Biased Judge Than Its Backbone?` `2612.33819`, `S1Skills` `2612.33864`, `PACT` Watermarking `2612.34308`, `Order-Blind / Slot-2 Position Bias` `2612.34397`, and `BridgeJEV` `2612.34670`).
- **Ecosystem Directory**: Synced `AnotiaWang/awesome-decision-models` to commit `fdde282b90` (`2026-12-21`, **322 → 328** items across 12 categories, adding Nace MCP/agent gates and `JevOss`).

### Architecture & Validation Refactors
- **Live Mathematical Pareto Frontier (`scripts/build_svgs.py`)**: Replaced hardcoded `pareto_names` with automatic upper-left `(median_ms, full_score)` envelope computation (`compute_pareto_frontier`) so superseded models can never drop off `assets/trajectory-pareto.svg`.
- **Dynamic Best-ECE & Live-Leader Parity (`scripts/build_excel.py`, `scripts/validate.py`)**: Excel Dashboard now dynamically derives lowest-ECE model labels and `jev_reference` names directly from `prism_data.json`, and `validate.py` asserts live `#1` text/vision model and SVG reference parity.

## [2026.12.17] — 2026-12-17

### Frontier Research, Model & Leaderboard Updates
- **Decision Index 0.4.1 (Text)** synced to HF Space commit `bc93d1d519` (`2026-12-15`): pool grew **363 → 383** evaluated text models (`REAX 1.4` remains #1 at **74.78**; added `Solon 1.0` #11, `Kestrel 27B v1` #16 at **1.77% ECE**, `PKU-KCL-Meteor-27B v1.5` #21 at **87.9 ms**, `Cloudflare Clef 2` #85 at `61.73` Full / `76.80` Public, `NVIDIA Nemotron-3.5-Decision-8B` #130 at **18.3 ms** NVFP4, `BIGAI GS1` family, and `OmAI VLX-Decide 1.0`).
- **Vision Decision Index 0.4** synced to `2026-12-12`: **101 → 104** evaluated vision models (`Piccolo 27B VL` leads at **76.77**; added `Cerno-VL 4B/2B` and `Evo Decision Vision 4B`).
- **Hosted Commercial APIs (14 → 18)** & **AA Decision Index v2.1**:
  - Added **Google DeepMind `Gemini Decision 2`** (`2026-12-15`): **+13 pts** jump, ties for **#1 on AA Decision Index v2.1 at `79`**, cuts API latency to **120–170 ms**, keeps **$0.10/M input · $0 output**, scans 100 PDFs in <1s, and routes raw audio without STT.
  - Added **Cloudflare `Clef 2`** (`Qwen4-35B-A3B` MoE, up to 32 images, Apache-2.0 + Workers AI), **Decision Models (`decisionmodels.io`)**, and **Inola Decider**.
- **Deep Open Models (30 → 40)**: Added deep entries for **NVIDIA `Nemotron-3.5-Decision-8B`** (with explicit uncalibrated-score disclosure), **Cloudflare `Clef 2`**, **BIGAI `GS1`**, **CUHK `LightDecision-1`**, **OmAI `VLX-Decide 1.0`**, **aiXcoder `aiXdecision-4B`**, **Decagon `Decibel-30B-A3B-v0`**, **PolyAI `Dialog-DCN-1`**, **Stanford `MANTA`**, and **TinyDecide (10M MCU) & Gyra (421M CLI Guard)**.
- **Curated Papers (36 → 48)** & **Inference Techniques (12 → 14)**: Added 12 verified arXiv papers (`JevPTS` `2612.15110`, `Decision Sink` `2612.16699`, `DeciderGraph` `2612.12067`, `Careful with your Decisions` `2612.11370`, `Decision Models Are Fast but Lenient Judges` `2612.12159`, `Question-Bottleneck Scoring` `2612.15884`, `gwskills` `2612.10543`, `When Can You Trust a Jev Probability?` `2612.07552`, `CogJev` `2611.00911`, `Confidence Is Not a Promise` `2610.36311`, `Not Better Rerankers` `2610.32318`, `When Multiple Choices Are Correct` `2610.29217`).
- **Ecosystem Directory**: Synced `AnotiaWang/awesome-decision-models` to commit `528922b7d2` (`2026-12-17`, **313 → 322** items across 12 categories).

### Architecture, UX & Automation Refactors
- **100% Portable & Offline-Reproducible Pipeline**: Replaced hardcoded local paths and `/tmp/dm_research` dependencies with `Path(__file__).resolve().parent.parent`, pinned compact upstream snapshots in `data/upstream/`, `scripts/fetch_upstream.py`, and one-command `scripts/build_all.py`.
- **Zero-Drift SSOT Synchronization**: Eliminated hardcoded dates and counts across `assets/app.js`, `scripts/build_svgs.py`, and `scripts/build_excel.py` (renamed `Ecosystem_313` → `Ecosystem_Full` and widened Excel formula ranges).
- **Observatory UX Upgrades**: Added interactive numeric column sorting on Text/Vision leaderboards, one-click CSV export for Leaderboards and Papers, Paper topic filter + Newest/Chronological sort, Ecosystem "Show All" toggle, and a 5th Live Prism Lab scenario for **Decision Sink (`arXiv:2612.16699`)**.
- **CI & Reusable AI Update Skill**: Added `.github/workflows/ci.yml` and shipped the reusable autonomous update & refactor skill at `.github/skills/decision-prism-update/`.

## [2026.12.04] — 2026-12-04

- Initial release of **Decision Prism**: interactive bilingual GitHub Pages observatory, 12-sheet EN & ZH formula-driven Excel workbooks, 8 standalone SVG plates, deep technical guides, 12 falsifiable 2026–2027 trends, and `EVIDENCE.md` ledger.
