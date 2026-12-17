<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism logo"></a>
</p>

<h1 align="center">Decision Prism</h1>
<p align="center"><strong>One state in. Calibrated typed probabilities out. Zero generated text.</strong></p>
<p align="center"><em>A bilingual, evidence-grounded observatory of frontier Decision Models (System One models): architectures, RLCD/CORA/JevPTS methods, Decision Index 0.4.1 (383 text + 104 vision) &amp; AA v2.1 leaderboards, 48 landmark papers, 322 ecosystem tools, and 2026–2027 trends.</em></p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="#5-autonomous-daily-updates--refactoring-ai-skill">AI Auto-Update Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img alt="Interactive Observatory" src="https://img.shields.io/badge/Interactive_Site-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="Excel EN" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="Excel ZH" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_表)-0891B2?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="Snapshot" src="https://img.shields.io/badge/Snapshot-2026--12--17-0F172A?style=for-the-badge"></a>
  <a href=".github/workflows/ci.yml"><img alt="CI" src="https://github.com/hyfine/decision-prism/actions/workflows/ci.yml/badge.svg"></a>
</p>

[![Decision Prism single-pass refraction diagram: State + Typed Schema -> Choice, Noul, Score, Null probability simplex](assets/hero-prism.en.svg)](https://hyfine.github.io/decision-prism/#lab)

---

## Why Decision Prism?

Since TypeSafe AI launched [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) on **September 15, 2026**, **Decision Models** (also called *System One models* or *typed probabilistic decision models*) have evolved in 93 days from a single startup API into a full production control plane backed by Google (`Gemini Decision 2`), OpenAI, Microsoft, NVIDIA (`Nemotron-3.5-Decision-8B`), Perplexity, Cloudflare (`Clef 2`), Liquid AI, IBM, vLLM Semantic Router, SGLang, Ollama, llama.cpp, and Hugging Face (`transformers.pipeline("decision")`).

Yet the field is also full of myths: *"type-safe = error-free"*, *"Brier loss = full RLCD"*, *"one-pass = zero security risk"*, and *"public leaderboard score = production calibration."* **Decision Prism** separates hype from verified engineering across **four evidence-graded layers**:

| Explore | What You Get | Direct Link |
|---|---|---|
| **Interactive Observatory** | Live Prism Simulator (Temperature $T$, Gate $\tau$, Jeva Open-Set Null / Decision Sink $\rho$), Light/Dark + EN/中文 switch, sortable 383-model leaderboard, CSV export & 322-item ecosystem | [**Open Live Site ↗**](https://hyfine.github.io/decision-prism/) |
| **Bilingual Excel Workbooks** | 12 formula-driven sheets: Dashboard, F1–F8 Taxonomy, DI 0.4.1 Text (383 pool) & Vision 0.4 (104 models), 18 Hosted APIs, 40 Deep Open Models, 14 Inference Techniques, 48 Papers, 322 Ecosystem Tools, Timeline & 12 Trends | [**EN Workbook**](data/Decision_Prism_Landscape_EN.xlsx) · [**中文汇总表**](data/Decision_Prism_Landscape_ZH.xlsx) |
| **Deep Technical Guides** | Formal math ($p_k$, Brier properness, OpenJev-RLCD two-stage gradients, Jeva option-memory equivariance, D3 partial non-causal masks, JevPTS & Decision Sink) & deployment selection matrix | [**Guide (EN)**](docs/guide.en.md) · [**技术指南 (中文)**](docs/guide.zh-CN.md) |
| **2026 → 2027 Frontier Trends** | 12 evidence-grounded predictions anchored to Oct–Dec 2026 papers (`JevPTS`, `Decision Sink`, `DeciderGraph`, `RLCDR`, `DM-PRM`, `One Offset`, `Too Fast to Doubt?`) — each with an explicit falsifier | [**Trends (EN)**](docs/trends-2026-2027.en.md) · [**趋势分析 (中文)**](docs/trends-2026-2027.zh-CN.md) |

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

### 93-Day SOTA Trajectory & Score–Latency Pareto Frontier

[![SOTA Trajectory and Score-Latency Pareto Frontier](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. Frontier Snapshot (2026-12-17)

### Decision Index 0.4.1 (Text: 383 Models + Jev 1.14 Ref)

> **Methodology in v0.4.1** ([commit `bc93d1d519`](https://huggingface.co/spaces/multimodalart/jev-decision-index), `2026-12-15`): Full score is **100% private** (`0.60 × Private Same-Skills + 0.40 × Private New-Domains`, equated to public scale). Public benchmarks carry 0% weight in Full so no entrant can overfit the ranking set. Latency is measured on `1 × NVIDIA RTX PRO 6000` (750 timed rows).

| Rank | Model | Org | Full ↓ | Public | ECE (%↓) | Median ms | Served Params | Backbone / Route |
|---:|---|---|---:|---:|---:|---:|---:|---|
| #1 | [REAX 1.4](https://huggingface.co/decisionmodels/REAX-1.4) | Bittensor SN-92 | **74.78** | 75.63 | **1.86%** | 155.0 | 88.63B | 3-model ensemble (FT + karpo-31B + d3-ultra) |
| #2 | [Duumvir Decider (31B)](https://huggingface.co/tardellirs/duumvir-decider) | tardellirs | **74.31** | 75.42 | 3.94% | 155.7 | 35.68B | Gemma-4-31B-it (multi-pass readout) |
| #3 | [karpo-decision-31B](https://huggingface.co/MachinePulseAI/karpo-decision-31B) | MachinePulse | **73.86** | 75.05 | 4.77% | **94.3** | 31.27B | Gemma-4-31B-it (top single model) |
| #4 | [LaaC (31B)](https://huggingface.co/SF-Foundation-DS) | SF-Foundation | **73.45** | 75.46 | 2.60% | 113.6 | 31.27B | Gemma-4-31B-it (full fine-tune) |
| #5 | [GLiDE 27B](https://huggingface.co/fastino/GLiDE-27B) | Fastino | **73.37** | 72.49 | 2.09% | 122.4 | 26.09B | Qwen3.8-27B (`glide-v1.2.1-loop`) |
| #9 | [Strands Decider v2 31B](https://github.com/strands-labs/strands-decider) | AWS Strands | **72.12** | 71.45 | 2.31% | 109.8 | 31.27B | Gemma-4-31B-it (Apache-2.0) |
| #10 | [Copernicus-31B](https://huggingface.co/spaces/multimodalart/jev-decision-index) | Poindexter Labs | **72.11** | 70.37 | **1.80%** | 154.8 | 31.27B | Gemma-4-31B-it (57B hits 1.43% ECE) |
| #16 | [Kestrel 27B v1](https://huggingface.co/spaces/multimodalart/jev-decision-index) | Community | **71.40** | 72.77 | **1.77%** | 137.9 | 26.09B | Qwen3.8-27B (top-20 calibration) |
| #21 | [PKU-KCL-Meteor-27B v1.5](https://huggingface.co/spaces/multimodalart/jev-decision-index) | PKU / KCL | **70.41** | 70.86 | 6.43% | **87.9** | 26.09B | Qwen3.8-27B (sub-90ms 27B) |
| #85 | [Clef 2](https://huggingface.co/Cloudflare/clef-2) | Cloudflare | **61.73** | 76.80 | 3.17% | 327.7 | 35B-A3B | Qwen4-35B-A3B MoE (Apache-2.0, ≤32 imgs) |
| #130 | [Nemotron-3.5-Decision-8B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4) | NVIDIA | **56.53** | 70.61 | 9.90%* | **18.3** | 8.49B | Bidirectional Diffusion-8B (*card warns uncalibrated) |
| REF | [Jev 1.14](https://docs.typesafe.ai/models) | TypeSafe AI | **60.24** | 60.70 | — | 196.0* | Undisclosed | Hosted API reference (*network RTT) |

- **Vision Decision Index 0.4** (104 models, `2026-12-12`): led by **Piccolo 27B VL** (**76.77**), **peshigigunu** (76.06), **WeMM-Decision** (75.99), **JDI-Decision-V1** (75.05), **peshashaga** (74.76), **Trio-Spark-Vision 0.3** (73.99), and **Valen-Decision 1.5 27B** (73.29).
- **Artificial Analysis Decision Index v2.1** (verified `2026-12-15`): **Google `Gemini Decision 2`** jumped **+13 points** to tie for **#1 at 79** (120–170 ms, $0.10/M input, 5 modalities), ahead of **Liquid AI `d1.3-ultra`** (**76.4**, Brier 0.148, 191 ms, $133/1M tasks — matching max-effort Claude Haiku 5.5 at **76.5** for **47× lower cost** and **169× faster speed**), **Base Labs Bison 31B** (**73.3**, best Brier **0.141**), **Perplexity Decider v1.3** (**70**), **Microsoft-Decision-1.1** (**68.0**), and **NVIDIA Nemotron-3.5-Decision-8B** (**66**).

### Hosted Commercial Decision APIs (All Major Vendors Bill Input Only · $0 Output)

| Vendor | Model | Input Price | Primitives | Modalities | Status (Dec 2026) |
|---|---|---:|---|---|---|
| [Google DeepMind](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) | `gemini-decision-2` | **$0.10 / 1M** | `yes/no / choice / score` | **Text, Img, Audio, Video, PDF** | GA (12-15, tied #1 AA @ **79**, 120–170 ms) |
| [Perplexity](https://huggingface.co/perplexity-ai/pplx-decider-v1.3) | `pplx-decider-v1.3 / Flash` | **$0.01–$0.02 / 1M** | `noul / choice / score / locate` | Text, Image | GA + Apache-2.0 weights (AA 70) |
| [TypeSafe AI](https://docs.typesafe.ai/models) | `jev-1.14.0` | **$0.042 / 1M** | `noul / choice / score / locate` | Text, JSON, Image | GA (64K ctx, fastest 92 ms AA) |
| [Microsoft Foundry](https://commandline.microsoft.com/microsoft-decision-model-ga/) | `Microsoft-Decision-1.1` | **$0.042 / 1M** | `noul / choice / score` | Text, JSON, ≤8 Images | GA (11-17, Gemma-4-26B-A4B, AA 68) |
| [Liquid AI](https://docs.liquid.ai/lfm/models/decision-models) | `d1.2 / d1.3-ultra` | **$0.02–$0.042 / 1M** | `noul / choice / score / extract` | Text, Image, Audio | GA (AA 76.4, ClaimBench 99.85%) + open `d1-2B` |
| [OpenAI](https://developers.openai.com/api/docs/guides/decisions) | `gpt-6-luna` Decisions | **$0.10 / 1M** | `predicate / choice / score` | Text, JSON, Image | GA + Azure Foundry |
| [Cloudflare](https://huggingface.co/Cloudflare/clef-2) | `Clef 2` (`Qwen4-35B-A3B`) | **$0.24 / 1M** / $0 | `noul / choice / score` | Text, JSON, **≤32 Images** | GA on Workers AI (12-11) + Apache-2.0 weights |

---

## 3. Latest Research & Mechanistic Audits (Nov–Dec 2026)

- **Prefill-Time Scaling & Abstention Sinks (Dec 2026)**:
  - [JevPTS](https://arxiv.org/abs/2612.15110): repeating `(state, question, options)` in **one forward pass** lifts **29 of 32** benchmark scores (`83.55%` vs `77.92%` on JevBench; `+10.07` pts on DecisionBench medium) with **zero generated tokens**.
  - [Decision Sink](https://arxiv.org/abs/2612.16699): under insufficient evidence, closed-set models are confidently wrong **33–39%** of the time; one evidence-independent extra option cuts this to **2–4%** training-free.
- **Decision Models Powering Agents, RL & Production Fintech**:
  - [DeciderGraph](https://arxiv.org/abs/2612.12067) constrains allowed paths in a procedural graph while a 9B decision model picks branches (**9–170×** lower cost per correct answer than LLM agents); [gwskills](https://arxiv.org/abs/2612.10543) restores large-library skill loading from **8% → 96%**; [Question-Bottleneck Scoring](https://arxiv.org/abs/2612.15884) complements a 300-feature production fraud model at a listed fintech.
  - [RLCDR](https://arxiv.org/abs/2611.25135) & [DM-PRM](https://arxiv.org/abs/2611.27068): calibrated 1-pass decision judges match answer-key RL on MATH and lift ALFWorld GRPO by **+20 pts** zero-shot.
- **Separating Accuracy from Calibration & Guarantees**:
  - [Confidence Is Not a Promise](https://arxiv.org/abs/2610.36311): point-estimate thresholds violate promised accuracy in **147/190** evals, while **Learn-then-Test (LTT)** holds in **190/190**.
  - [When Can You Trust a Jev Probability?](https://arxiv.org/abs/2612.07552) & [UniJev](https://arxiv.org/abs/2610.25784): Brier terms preserve measurement validity; RL-free **CORA** fixes visual ECE where 4/5 RLCD variants fail.
- **Hard Reality Checks & New Security Surfaces**:
  - [Careful with your Decisions](https://arxiv.org/abs/2612.11370): a decision model sharing a backbone with a vendor's flagship LLM serves as a cheap surrogate to **jailbreak, inject, and distill** that LLM.
  - [Decision Models Are Fast but Lenient Judges](https://arxiv.org/abs/2612.12159) (Scale AI): Jev accepts **37%** of wrong answers to questions it solves itself; providing a reference answer—not rewording—fixes leniency.
  - [One Offset, Many Models](https://arxiv.org/abs/2611.39674), [Too Fast to Doubt?](https://arxiv.org/abs/2611.27679) (81.2% 2-shot injection), [Fast Decisions, Hidden Risks](https://arxiv.org/abs/2611.38709) (1,359 flaws in 523 apps), and [When Multiple Choices Are Correct](https://arxiv.org/abs/2610.29217) (39–65% multi-label exact-set accuracy).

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
│   ├── trajectory-pareto.svg             # 93-day SOTA climb + Score-Latency Pareto frontier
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
