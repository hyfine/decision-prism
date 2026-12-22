<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism logo"></a>
</p>

<h1 align="center">Decision Prism</h1>
<p align="center"><strong>One state in. Calibrated typed probabilities out. Zero generated text.</strong></p>
<p align="center"><em>A bilingual, evidence-grounded observatory of frontier Decision Models (System One models): architectures, RLCD/CORA/JevPTS/Two-Speed methods, Decision Index 0.4.1 (406 text + 107 vision) &amp; AA v2.1 leaderboards, 58 landmark papers, 328 ecosystem tools, and 2026–2027 trends.</em></p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="#5-autonomous-daily-updates--refactoring-ai-skill">AI Auto-Update Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img alt="Interactive Observatory" src="https://img.shields.io/badge/Interactive_Site-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="Excel EN" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="Excel ZH" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_表)-0891B2?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="Snapshot" src="https://img.shields.io/badge/Snapshot-2026--12--22-0F172A?style=for-the-badge"></a>
  <a href=".github/workflows/ci.yml"><img alt="CI" src="https://github.com/hyfine/decision-prism/actions/workflows/ci.yml/badge.svg"></a>
</p>

[![Decision Prism single-pass refraction diagram: State + Typed Schema -> Choice, Noul, Score, Null probability simplex](assets/hero-prism.en.svg)](https://hyfine.github.io/decision-prism/#lab)

---

## Why Decision Prism?

Since TypeSafe AI launched [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) on **September 15, 2026**, **Decision Models** (also called *System One models* or *typed probabilistic decision models*) have evolved in 98 days from a single startup API into a full production control plane backed by Google (`Gemini Decision 2`), Fastino (`GLiDE v1.3`), TypeSafe (`Jev 1.16 LTSafe`), OpenAI, Microsoft, NVIDIA (`Nemotron-3.5-Decision-8B`), Perplexity, Cloudflare (`Clef 2`), Subquadratic (`SubQ Snap 1.3`), Liquid AI, Nace (`Drex Max v2`), IBM, vLLM Semantic Router, SGLang, Ollama, llama.cpp, and Hugging Face (`transformers.pipeline("decision")`).

Yet the field is also full of myths: *"type-safe = error-free"*, *"Brier loss = full RLCD"*, *"one-pass = zero security risk"*, and *"public leaderboard score = production calibration."* **Decision Prism** separates hype from verified engineering across **four evidence-graded layers**:

| Explore | What You Get | Direct Link |
|---|---|---|
| **Interactive Observatory** | Live Prism Simulator (Temperature $T$, Gate $\tau$, Jeva Open-Set Null / Decision Sink $\rho$), Light/Dark + EN/中文 switch, sortable 406-model leaderboard, CSV export & 328-item ecosystem | [**Open Live Site ↗**](https://hyfine.github.io/decision-prism/) |
| **Bilingual Excel Workbooks** | 12 formula-driven sheets: Dashboard, F1–F8 Taxonomy, DI 0.4.1 Text (406 pool) & Vision 0.4 (107 models), 20 Hosted APIs, 44 Deep Open Models, 14 Inference Techniques, 58 Papers, 328 Ecosystem Tools, Timeline & 12 Trends | [**EN Workbook**](data/Decision_Prism_Landscape_EN.xlsx) · [**中文汇总表**](data/Decision_Prism_Landscape_ZH.xlsx) |
| **Deep Technical Guides** | Formal math ($p_k$, Brier properness, OpenJev-RLCD two-stage gradients, Jeva option-memory equivariance, D3/GLiDE partial non-causal masks, JevPTS, Decision Sink & Two-Speed distillation) | [**Guide (EN)**](docs/guide.en.md) · [**技术指南 (中文)**](docs/guide.zh-CN.md) |
| **2026 → 2027 Frontier Trends** | 12 evidence-grounded predictions anchored to Oct–Dec 2026 papers (`One Model Two Speeds`, `S1Skills`, `PACT`, `Slot-2 Bias`, `JevPTS`, `Decision Sink`, `DeciderGraph`, `RLCDR`) — each with an explicit falsifier | [**Trends (EN)**](docs/trends-2026-2027.en.md) · [**趋势分析 (中文)**](docs/trends-2026-2027.zh-CN.md) |

---

## 1. Visual Architecture & Field Plates

### Six Canonical Architectures Behind One `/v1/systemone` Interface

A decision model is **not** one Transformer architecture. The same typed request can run on a frozen option-token readout (`F1`), a bidirectional ModernBERT encoder (`F2`), a partial non-causal hybrid with a 255-slot FP32 head (`D3`), a shared-prefix pointer tree (`Kev`), an independent option-memory stack with an explicit null gate (`Jeva-4B`), or a shared-KV `aLoRA` / looped `System 1.5` escalation engine.

[![Six Canonical Decision Model Architectures](assets/architecture-plates.svg)](https://hyfine.github.io/decision-prism/#architectures)

### End-to-End Inference Control Plane & Offline Training Routes

[![Inference and Training Flowchart](assets/workflow-flowchart.svg)](https://hyfine.github.io/decision-prism/#flow)

### Orthogonal Method Family Tree (`F1`–`F8`)

[![Orthogonal Method Family Tree](assets/family-tree.svg)](https://hyfine.github.io/decision-prism/#maps)

### Five-Track Parallel Evolution Swimlanes (1950 → Dec 2026)

[![Five-Track Evolution Swimlanes](assets/evolution-swimlanes.svg)](https://hyfine.github.io/decision-prism/#maps)

### 98-Day SOTA Trajectory & Live Score–Latency Pareto Frontier

[![SOTA Trajectory and Score-Latency Pareto Frontier](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. Frontier Snapshot (2026-12-22)

### Decision Index 0.4.1 (Text: 406 Models + Jev 1.16 Ref)

> **Methodology in v0.4.1** ([commit `3c7e6c3ed7`](https://huggingface.co/spaces/multimodalart/jev-decision-index), `2026-12-21`, Push 30): Full score is **100% private** (`0.60 × Private Same-Skills + 0.40 × Private New-Domains`, equated to public scale). Public benchmarks carry 0% weight in Full so no entrant can overfit the ranking set. Latency is measured on `1 × NVIDIA RTX PRO 6000` (750 timed rows). The hosted reference upgraded to **`Jev 1.16`** (`66.25`, +6.01 over `Jev 1.14`).

| Rank | Model | Org | Full ↓ | Public | ECE (%↓) | Median ms | Served Params | Backbone / Route |
|---:|---|---|---:|---:|---:|---:|---:|---|
| #1 | [Duumvir Decider (31B)](https://huggingface.co/tardellirs/duumvir-decider) | tardellirs | **74.31** | 75.42 | 3.94% | 155.7 | 35.68B | Gemma-4-31B-it (multi-pass readout) |
| #2 | [REAX 1.5](https://huggingface.co/decisionmodels/REAX-1.5) | Bittensor SN-92 | **74.03** | 75.48 | **2.06%** | **62.0** | Ensemble | Apache-2.0 ensemble (2.5× faster than REAX 1.4) |
| #3 | [karpo-decision-31B](https://huggingface.co/MachinePulseAI/karpo-decision-31B) | MachinePulse | **73.86** | 75.05 | 4.77% | 94.3 | 31.27B | Gemma-4-31B-it (top single model) |
| #4 | [LaaC (31B)](https://huggingface.co/SF-Foundation-DS) | SF-Foundation | **73.45** | 75.46 | 2.60% | 113.6 | 31.27B | Gemma-4-31B-it (full fine-tune) |
| #5 | [GLiDE 27B](https://huggingface.co/fastino/GLiDE-27B) | Fastino | **73.37** | 72.49 | 2.09% | 122.4 | 26.09B | Qwen3.8-27B (`arXiv:2611.26509` 24L loop) |
| #9 | [Strands Decider v2 31B](https://github.com/strands-labs/strands-decider) | AWS Strands | **72.12** | 71.45 | 2.31% | 109.8 | 31.27B | Gemma-4-31B-it (Apache-2.0) |
| #13 | [IF-YFXJ-27B v4](https://huggingface.co/peng12345/IF-YFXJ-27B-v4) | Community | **71.79** | 74.33 | 2.46% | **77.4** | 26.09B | Qwen3.8-27B (sub-80ms 27B) |
| #27 | [Seligo2-31B](https://huggingface.co/OmniJev/Seligo2-31B) | OmniJev | **70.21** | 73.58 | **1.34%** | **78.2** | 31.27B | Gemma-4-31B-it (Apache-2.0, tied best top-35 ECE) |
| #32 | [H2O Lightning 27B v2.0](https://huggingface.co/h2oai/h2o-lightning-27b) | H2O.ai | **69.96** | 70.92 | **1.34%** | 107.7 | 26.09B | Qwen3.8-27B (tied best top-35 ECE, Vision #17) |
| #96 | [Clef 2](https://huggingface.co/Cloudflare/clef-2) | Cloudflare | **61.73** | 76.80 | 3.17% | 327.7 | 35B-A3B | Qwen4-35B-A3B MoE (Apache-2.0, ≤32 imgs) |
| #140 | [Nemotron-3.5-Decision-8B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4) | NVIDIA | **56.53** | 70.61 | 9.90%* | **18.3** | 8.49B | Bidirectional Diffusion-8B (*card warns uncalibrated) |
| REF | [Jev 1.16 (LTSafe)](https://docs.typesafe.ai/changelog) | TypeSafe AI | **66.25** | 64.57 | 8.77% | 189.5* | Undisclosed | Hosted LTSafe API reference (*network RTT) |

- **Vision Decision Index 0.4** (107 models, `2026-12-21`): **new `#1` [JDI Decision 1.6 (27B)](https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6)** (**78.39** Full, **`0.99%` ECE** — first sub-1% ECE Vision leader!), **`#2` [sleabhac (Qwen3.8 27B)](https://huggingface.co/plantwaterer/sleabhac)** (**77.08**, Apache-2.0), **`#3` Piccolo 27B VL** (76.77), **`#4` peshigigunu** (76.06), **`#5` WeMM-Decision** (75.99).
- **Artificial Analysis Decision Index v2.1** (verified `2026-12-18`): **[Fastino GLiDE v1.3](https://arxiv.org/abs/2611.26509)** edges into **#1 unrounded at `79.14`** (displayed `79`, `$142/1M` tasks — 5.5× cheaper than v1.2, `351 ms`), tied on display with **[Google Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)** (**`78.63`**, displayed `79`, Brier **`0.14`**, **`123 ms`/task** fastest frontier model, `$341/1M`), followed by **[SubQ Snap 1.3](https://subq.ai/subq-snap-1-2)** (**`76.9`**, `138 ms`, `$137/1M`, **393K ctx**), **Liquid AI `d1.3-ultra`** (**`76.4`**, Brier `0.148`, `$133/1M`, active GA), and **Base Labs `Bison-1`** (**`75.9`**, top open-weights AA score, Brier **`0.141`**).

### Hosted Commercial Decision APIs (All Major Vendors Bill Input Only · $0 Output)

| Vendor | Model | Input Price | Primitives | Modalities | Status (Dec 2026) |
|---|---|---:|---|---|---|
| [Fastino AI](https://arxiv.org/abs/2611.26509) | `GLiDE v1.3` / `27B` | **$142 / 1M tasks** | `noul / choice / score` | Text, JSON, Image | GA (#1 AA **`79.14`**; 66K ctx; 27B preview open) |
| [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | `gemini-decision-2` | **$0.10 / 1M** | `yes/no / choice / score` | **Text, Img, Audio, Video, PDF** | GA (12-15, AA **`78.63`**, **123 ms**, Brier 0.14) |
| [Subquadratic](https://subq.ai/subq-snap-1-2) | `SubQ Snap 1.3` | **$137 / 1M tasks** | `noul / choice / score` | Text, JSON, Image | GA (#3 AA **`76.9`**, **393K ctx** linear SSA) |
| [TypeSafe AI](https://docs.typesafe.ai/changelog) | `jev-1.16.0` (LTSafe) | **$0.042 / 1M** | `noul / choice / score / locate` | Text, JSON, Image | GA (12-16, **24-mo LTSafe**, `66.25` DI ref) |
| [Liquid AI](https://docs.liquid.ai/api/models) | `d1.2 / d1.3-ultra` | **$0.02–$0.042 / 1M** | `noul / choice / score / extract` | Text, Image, Audio | Active GA (AA `76.4`, legacy `d1/d1.1` deprecated) |
| [Perplexity](https://huggingface.co/perplexity-ai/pplx-decider-v1.3) | `pplx-decider-v1.3 / Flash` | **$0.01–$0.02 / 1M** | `noul / choice / score / locate` | Text, Image | GA + Apache-2.0 weights (AA `70.4`, `$68/1M`) |
| [Microsoft Foundry](https://commandline.microsoft.com/microsoft-decision-model-ga/) | `Microsoft-Decision-1.1` | **$0.042 / 1M** | `noul / choice / score` | Text, JSON, ≤8 Images | GA (11-17, Gemma-4-26B-A4B, AA `68.0`) |
| [Nace AI](https://console.nace.ai/docs/drex/reference/models) | `Drex Max v2` | **$0.04 / 1M** | `noul / choice / score` | Text, JSON, Image | GA (12-11, 262K ctx + official MCP / CLI gates) |
| [Cloudflare](https://huggingface.co/Cloudflare/clef-2) | `Clef 2` (`Qwen4-35B-A3B`) | **$0.24 / 1M** / $0 | `noul / choice / score` | Text, JSON, **≤32 Images** | GA on Workers AI (12-11) + Apache-2.0 weights |

---

## 3. Latest Research & Mechanistic Audits (Dec 2026)

- **Two-Speed Self-Distillation, Prefill Scaling & Abstention Sinks**:
  - [One Model, Two Speeds](https://arxiv.org/abs/2612.31084): self-distills reasoning marginals into calibrated single-pass decision modes inside **one LM** via multi-view self-consistency.
  - [GLiDE](https://arxiv.org/abs/2611.26509): Fastino's architectural paper detailing 48 causal DeltaNet + 16 non-causal full-attn + 255-way readout + 24-layer recurrent depth loop distilled from reasoning teachers (`73.37` DI, `2.09%` ECE).
  - [JevPTS](https://arxiv.org/abs/2612.15110) (prefill-time scaling lifts 29/32 scores with **0 output tokens**) & [Decision Sink](https://arxiv.org/abs/2612.16699) (one extra option cuts insufficient-evidence confident errors **33–39% → 2–4%**).
- **Real-World Clinical, Agent-Skill, Audio & Pathology Benchmarks**:
  - [Physician-Validated Clinical Rubric Grading](https://arxiv.org/abs/2612.09244): across 8,496 physician-graded clinical evaluations, Jev 1.14 reaches **98.0%** agreement vs. Gemini 3.8 Flash **94.0%** at **$0.21 vs. $15.00** (71× cheaper, 12× faster).
  - [S1Skills](https://arxiv.org/abs/2612.33864): on a noisy **10,000-skill** library, System-1 selection matches LLM-judge accuracy **31× faster** (+18–23% end-to-end agent reward); [DeciderGraph](https://arxiv.org/abs/2612.12067) cuts multi-step agent cost **9–170×**; [DECIDE](https://arxiv.org/abs/2612.28106) benchmarks 4,867 live-call audio decisions; [BridgeJEV](https://arxiv.org/abs/2612.34670) cuts pathology option-reversal flips to **0.21%**.
- **Deep Judge-Bias, Watermarking & Security Audits (Dec 17–21)**:
  - [Order-Blind, or Just Blind to the Test?](https://arxiv.org/abs/2612.34397): uncovers **slot-2 preference** missed by standard primacy/recency tests (~1 in 5 items flip despite flat mean accuracy); 2-order probability averaging reliably improves stability.
  - [Is a Decision Model a Less Biased Judge Than Its Backbone?](https://arxiv.org/abs/2612.33819): across 3,646 pairs (267K judgments), Clef beats 1-token Qwen on swap stability and cue resistance, **but CoT backbones reverse accuracy (`90.1%` vs `77.5%`) and popularity bias at 27B**.
  - [PACT](https://arxiv.org/abs/2612.34308): first action-verifiable watermarking framework for Jev-like decision models via secret semantic markers trained during RLCD.
  - [Careful with your Decisions](https://arxiv.org/abs/2612.11370) (shared-backbone LLM surrogate attacks), [Lenient Judges](https://arxiv.org/abs/2612.12159) (37% wrong-answer acceptance without reference), [Confidence Is Not a Promise](https://arxiv.org/abs/2610.36311) (Learn-then-Test 190/190 vs point thresholds 43/190), and [One Offset, Many Models](https://arxiv.org/abs/2611.39674).

---

## 4. Repository Layout & Reproducibility

```text
decision-prism/
├── index.html                            # Interactive bilingual GitHub Pages observatory (EN default + 中文 toggle)
├── assets/
│   ├── prism-mark.svg                    # Brand mark
│   ├── hero-prism.{en,zh}.svg            # Animated single-pass refraction hero plates
│   ├── architecture-plates.svg           # 6-architecture comparative visual atlas
│   ├── workflow-flowchart.svg            # Inference control plane + 3 post-training routes
│   ├── evolution-swimlanes.svg           # 5-track parallel evolution swimlanes
│   ├── family-tree.svg                   # Orthogonal F1–F8 method family tree
│   ├── trajectory-pareto.svg             # SOTA climb + live Score-Latency Pareto frontier
│   └── style.css & app.js                # Zero-dependency observatory UI (Light/Dark, EN/中文, sort, CSV export)
├── data/
│   ├── upstream/                         # Pinned compact upstream snapshots (manifest + DI Text/Vision + awesome)
│   ├── prism_data.json                   # Canonical verified dataset (single source of truth)
│   ├── Decision_Prism_Landscape_EN.xlsx  # 12-sheet formula-driven English Excel workbook
│   └── Decision_Prism_Landscape_ZH.xlsx  # 12-sheet formula-driven Chinese Excel workbook
├── docs/
│   ├── guide.en.md & guide.zh-CN.md      # Deep technical guide (math, RLCD, Jeva, D3, Kev, Laya, JevPTS, selection)
│   └── trends-2026-2027.{en,zh-CN}.md    # 12 evidence-tested trends & falsifiable 2027 calls
├── scripts/
│   ├── fetch_upstream.py                 # Live upstream fetcher (HF Space DI Text/Vision + awesome-decision-models)
│   ├── build_data.py                     # Canonical offline-reproducible dataset builder
│   ├── build_excel.py                    # Reproducible EN + ZH Excel workbook generator
│   ├── build_svgs.py                     # SSOT-driven standalone SVG generator
│   ├── validate.py                       # Full integrity & SSOT validator (JSON, Excel, SVGs, links, JS, Skill)
│   └── build_all.py                      # One-command deterministic build + validation orchestrator
├── .github/
│   ├── workflows/ci.yml                  # Automated CI build, JS syntax check & integrity validation
│   └── skills/decision-prism-update/     # Reusable AI Skill (SKILL.md + references/update-checklist.md)
├── EVIDENCE.md · CHANGELOG.md · CONTRIBUTING.md · CITATION.cff · LICENSE
```

Run locally with zero dependencies (Python 3.10+ + `openpyxl` for rebuilding `.xlsx`):

```bash
python3 -m http.server 8787
# Open http://127.0.0.1:8787/

# Offline deterministic rebuild & full validation:
python3 scripts/build_all.py

# Or refresh live upstream leaderboards & awesome-list first:
python3 scripts/build_all.py --fetch
```

---

## 5. Autonomous Daily Updates & Refactoring (AI Skill)

This repository ships with a dedicated, reusable AI agent skill — **[`decision-prism-update`](.github/skills/decision-prism-update/SKILL.md)** (with exact schemas & invariants in [`references/update-checklist.md`](.github/skills/decision-prism-update/references/update-checklist.md)) — enabling AI coding assistants (GitHub Copilot CLI / VS Code Copilot / Claude Code / Codex) to autonomously fetch new leaderboards, search arXiv & Hugging Face for new Decision Model papers and repos, apply evidence-graded bilingual updates, audit & refactor the repository, rebuild every artifact, and pass all validation gates.

### Where the Skill Lives & Optional Global Install

- **In-repository (auto-discovered in VS Code Copilot / Copilot CLI / workspace agents):** `.github/skills/decision-prism-update/SKILL.md`
- **Optional user-global install (invoke from any directory):**

```bash
# GitHub Copilot CLI / VS Code user skills
mkdir -p ~/.copilot/skills
cp -r .github/skills/decision-prism-update ~/.copilot/skills/

# Claude Code user skills (optional)
mkdir -p ~/.claude/skills
cp -r .github/skills/decision-prism-update ~/.claude/skills/
```

### Ready-to-Use Prompts

| Mode | Example Prompt |
|---|---|
| **Full Daily Update + Refactor (Default)** | `/decision-prism-update` — or: *"Use the `decision-prism-update` skill to fetch the latest Jev Decision Index Text/Vision leaderboards and awesome-decision-models, search arXiv/Hugging Face/vendor blogs for new Decision Models papers and repos since `SNAPSHOT_DATE`, update all bilingual SSOT data/Excel/SVGs/docs, globally audit & refactor if needed, run `python3 scripts/build_all.py` + `node --check assets/app.js`, and commit + push."* |
| **Leaderboards & Ecosystem Refresh Only** | *"Run `decision-prism-update` in Leaderboard & Ecosystem Refresh mode: execute `python3 scripts/fetch_upstream.py`, sync `SNAPSHOT_DATE` and pinned commits, run `python3 scripts/build_all.py`, and commit."* |
| **Repo Audit & Refactor Only** | *"Run `decision-prism-update` in Audit & Refactor mode: review `scripts/`, `assets/`, `index.html`, SVGs, Excel formulas, and CI for SSOT drift, UX improvements, or validation gaps, apply surgical refactors, and verify with `python3 scripts/build_all.py`."* |

---

## Citation & License

- Code & site assets: [MIT License](LICENSE). Documentation, diagrams, and compiled Excel datasets: CC-BY-4.0. All cited papers, models, and repositories retain their upstream licenses. See [EVIDENCE.md](EVIDENCE.md), [CHANGELOG.md](CHANGELOG.md), and [CITATION.cff](CITATION.cff).
