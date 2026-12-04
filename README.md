<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism logo"></a>
</p>

<h1 align="center">Decision Prism</h1>
<p align="center"><strong>One state in. Calibrated typed probabilities out. Zero generated text.</strong></p>
<p align="center"><em>A bilingual, evidence-grounded observatory of frontier Decision Models (System One models): architectures, RLCD/CORA training, Decision Index 0.4.1 leaderboards, 36 landmark papers, 313 ecosystem tools, and 2026–2027 trends.</em></p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/"><img alt="Interactive Observatory" src="https://img.shields.io/badge/Interactive_Site-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="Excel EN" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="Excel ZH" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_表)-0891B2?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="Snapshot" src="https://img.shields.io/badge/Snapshot-2026--12--04-0F172A?style=for-the-badge"></a>
</p>

[![Decision Prism single-pass refraction diagram: State + Typed Schema -> Choice, Noul, Score, Null probability simplex](assets/hero-prism.en.svg)](https://hyfine.github.io/decision-prism/#lab)

---

## Why Decision Prism?

Since TypeSafe AI launched [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) on **September 15, 2026**, **Decision Models** (also called *System One models* or *typed probabilistic decision models*) have evolved in 80 days from a single startup API into an entire production control plane backed by OpenAI, Google, Microsoft, Perplexity, Cloudflare, Liquid AI, IBM, NVIDIA, vLLM Semantic Router, SGLang, Ollama, llama.cpp, and Hugging Face (`transformers.pipeline("decision")`).

Yet the field is also full of myths: *"type-safe = error-free"*, *"Brier loss = full RLCD"*, *"one-pass = zero security risk"*, and *"public leaderboard score = production calibration."* **Decision Prism** separates hype from verified engineering across **four evidence-graded layers**:

| Explore | What You Get | Direct Link |
|---|---|---|
| **Interactive Observatory** | Live Prism Simulator (Temperature $T$, Gate $\tau$, Jeva Open-Set Null $\rho$), Light/Dark + EN/中文 switch, searchable 363-model leaderboard & 313-item ecosystem | [**Open Live Site ↗**](https://hyfine.github.io/decision-prism/) |
| **Bilingual Excel Workbooks** | 12 formula-driven sheets: Dashboard, F1–F8 Taxonomy, Decision Index 0.4.1 Text & Vision 0.4, 14 Hosted APIs, 30 Deep Open Models, 36 Papers, 313 Ecosystem Tools, Timeline & 12 Trends | [**EN Workbook**](data/Decision_Prism_Landscape_EN.xlsx) · [**中文汇总表**](data/Decision_Prism_Landscape_ZH.xlsx) |
| **Deep Technical Guides** | Formal math ($p_k$, Brier properness, OpenJev-RLCD two-stage gradients, Jeva option-memory equivariance, D3 partial non-causal masks) & deployment selection matrix | [**Guide (EN)**](docs/guide.en.md) · [**技术指南 (中文)**](docs/guide.zh-CN.md) |
| **2026 → 2027 Frontier Trends** | 12 evidence-grounded predictions anchored to Nov–Dec 2026 papers (`RLCDR`, `DM-PRM`, `One Offset`, `Too Fast to Doubt?`, `System 1.5`) — each with an explicit falsifier | [**Trends (EN)**](docs/trends-2026-2027.en.md) · [**趋势分析 (中文)**](docs/trends-2026-2027.zh-CN.md) |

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

### 80-Day SOTA Trajectory & Score–Latency Pareto Frontier

[![SOTA Trajectory and Score-Latency Pareto Frontier](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. Frontier Snapshot (2026-12-04)

### Decision Index 0.4.1 (Text: 363 Models + Jev 1.14 Ref)

> **Methodology change in v0.4.1** ([commit `979dc721e2`](https://huggingface.co/spaces/multimodalart/jev-decision-index)): Full score is now **100% private** (`0.60 × Private Same-Skills + 0.40 × Private New-Domains`, equated to public scale). Public benchmarks carry 0% weight in Full so no entrant can overfit the ranking set. Latency is measured on `1 × NVIDIA RTX PRO 6000` (750 timed rows).

| Rank | Model | Org | Full ↓ | Public | ECE (%↓) | Median ms | Served Params | Backbone / Route |
|---:|---|---|---:|---:|---:|---:|---:|---|
| #1 | [REAX 1.4](https://huggingface.co/decisionmodels/REAX-1.4) | Bittensor SN-92 | **74.78** | 75.63 | **1.86%** | 155.0 | 88.63B | 3-model ensemble (FT + karpo-31B + d3-ultra) |
| #2 | [Duumvir Decider (31B)](https://huggingface.co/tardellirs/duumvir-decider) | tardellirs | **74.31** | 75.42 | 3.94% | 155.7 | 35.68B | Gemma-4-31B-it (multi-pass readout) |
| #3 | [karpo-decision-31B](https://huggingface.co/MachinePulseAI/karpo-decision-31B) | MachinePulse | **73.86** | 75.05 | 4.77% | **94.3** | 31.27B | Gemma-4-31B-it (top single model) |
| #4 | [LaaC (31B)](https://huggingface.co/SF-Foundation-DS) | SF-Foundation | **73.45** | 75.46 | 2.60% | 113.6 | 31.27B | Gemma-4-31B-it (full fine-tune) |
| #5 | [GLiDE 27B](https://huggingface.co/fastino/GLiDE-27B) | Fastino | **73.37** | 72.49 | 2.09% | 122.4 | 26.09B | Qwen3.8-27B (`glide-v1.2.1-loop`) |
| #8 | [KnowLine 31B Gen2](https://huggingface.co/PelaAI/KnowLine-31B-Gen2) | PelaAI | **72.25** | 73.00 | 2.11% | 205.0 | 31.27B | Gemma-4-31B-it (self-evolving loop) |
| #9 | [Strands Decider v2 31B](https://github.com/strands-labs/strands-decider) | AWS Strands | **72.12** | 71.45 | 2.31% | 109.8 | 31.27B | Gemma-4-31B-it (Apache-2.0) |
| #10 | [Copernicus-31B](https://huggingface.co/spaces/multimodalart/jev-decision-index) | Poindexter Labs | **72.11** | 70.37 | **1.80%** | 154.8 | 31.27B | Gemma-4-31B-it (57B hits 1.43% ECE) |
| #14 | [Sieve 31B v4](https://huggingface.co/sthanika-ai/Sieve-31B-v4) | Sthānika AI | **71.52** | 72.01 | 5.92% | 223.9 | 31.27B | Gemma-4-31B-it (bidirectional global attn) |
| #21 | [vLLM-SR d3-ultra](https://huggingface.co/collections/vllm-sr/decision-30) | vLLM-SR | **70.18** | 71.57 | 6.66% | 200.5 | 26.09B | Qwen3.8-27B (partial non-causal + 255-code) |
| REF | [Jev 1.14](https://docs.typesafe.ai/models) | TypeSafe AI | **60.24** | 60.70 | — | 196.0* | Undisclosed | Hosted API reference (*network RTT) |

- **Vision Decision Index 0.4** (101 models, 2026-12-03): led by **Piccolo 27B VL** (**76.77**), **peshigigunu** (76.06), **WeMM-Decision** (75.99), **Valen-Decision 1.5 27B** (73.29), **H2O Lightning 31B v1.3.0** (72.87), **Perplexity Decider v1.3** (72.78), and **vLLM-SR d3-turbo v1.1** (72.46).
- **Artificial Analysis Decision Index v2.1** (2026-12-02): led by **Liquid AI `d1.3-ultra`** (**76.4**, Brier 0.148, 191 ms, $133/1M tasks — matching max-effort Claude Haiku 5.5 at **76.5** for **47× lower cost** and **169× faster speed**!), with **Base Labs Bison 31B** achieving the best Brier score (**0.141**) and **Microsoft-Decision-1.1** scoring **68.0**.

### Hosted Commercial Decision APIs (All Major Vendors Bill Input Only · $0 Output)

| Vendor | Model | Input Price | Primitives | Modalities | Status (Dec 2026) |
|---|---|---:|---|---|---|
| [Perplexity](https://huggingface.co/perplexity-ai/pplx-decider-v1.3) | `pplx-decider-v1.3` | **$0.02 / 1M** | `noul / choice / score / locate` | Text, Image | GA + Apache-2.0 weights |
| [TypeSafe AI](https://docs.typesafe.ai/models) | `jev-1.14.0` | **$0.042 / 1M** | `noul / choice / score / locate` | Text, JSON, Image | GA (64K ctx) |
| [Microsoft Foundry](https://commandline.microsoft.com/microsoft-decision-model-ga/) | `Microsoft-Decision-1.1` | **$0.042 / 1M** | `noul / choice / score` | Text, JSON, ≤8 Images | GA (2026-11-17, Gemma-4-26B-A4B) |
| [Liquid AI](https://docs.liquid.ai/lfm/models/decision-models) | `d1.2 / d1.3-ultra` | **$0.02–$0.042 / 1M** | `noul / choice / score / extract` | Text, Image, Audio | GA (#1 AA DI v2.1) + open `d1-2B` |
| [OpenAI](https://developers.openai.com/api/docs/guides/decisions) | `gpt-6-luna` Decisions | **$0.10 / 1M** | `predicate / choice / score` | Text, JSON, Image | Public Beta→GA + Azure Foundry |
| [Google DeepMind](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | `gemini-decision-1` | **$0.10 / 1M** | `yes/no / choice / score` | **Text, Img, Audio, Video, PDF** | GA (262K ctx, up to 1,000 Qs/call) |
| [Cloudflare](https://huggingface.co/Cloudflare/clef) | `Clef / Flash / Omni` | Workers AI / $0 | `noul / choice / score` | Text, Image, Audio | GA + Apache-2.0 weights |

---

## 3. Latest Research & Mechanistic Audits (Nov–Dec 2026)

- **Decision Models Powering RL**: [RLCDR](https://arxiv.org/abs/2611.25135) turns a calibrated one-pass decision judge (~100 labels) into a reference-free RL reward matching answer-key training on MATH; [DM-PRM](https://arxiv.org/abs/2611.27068) lifts GRPO on ALFWorld by **+20 points** on a 1.5B policy zero-shot.
- **Separating Accuracy from Calibration**: [UniJev](https://arxiv.org/abs/2610.25784) benchmarks 5 RLCD variants across text/image/video, showing 4 of 5 worsen visual ECE while RL-free **CORA** improves calibration without losing accuracy.
- **First-Principles Structure & Order Invariance**: [Jeva](https://arxiv.org/abs/2610.18773v2) proves exact permutation equivariance, explicit open-set null coverage ($p_\perp = 1-\rho$), and **27.98×** warm option-cache reuse; [Tree-Attention](https://arxiv.org/abs/2611.31174) cuts order sensitivity to ≤1.1 pts training-free; [Optio-Audio-Jev](https://arxiv.org/abs/2612.04027) scales audio readouts past 50+ options.
- **Hard Reality Checks**:
  - [One Offset, Many Models](https://arxiv.org/abs/2611.39674): weight-space audit of 31 open releases shows **one constant prompt-independent offset** explains most fine-tuning gains.
  - [Fast Decisions, Hidden Risks](https://arxiv.org/abs/2611.38709): 1,359 vulnerabilities across 523 System One apps.
  - [Too Fast to Doubt?](https://arxiv.org/abs/2611.27679) & [Nudging Decision Models](https://arxiv.org/abs/2611.09264): 81.2% 2-shot prompt-injection success and 97.5–99.9% digital-default steering on pure System-1 models.
  - [Clone-Invariant Choice Heads](https://arxiv.org/abs/2611.39947), [Where the Image Sits](https://arxiv.org/abs/2611.28535), [DecisionReplay](https://arxiv.org/abs/2611.34627), and [Confident, Not Calibrated](https://arxiv.org/abs/2612.00235): expose clone dilution (96%→57%), image-suffix flips (41%), correlated failures (72% same wrong option), and Laya order instability (28%).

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
│   ├── trajectory-pareto.svg             # 80-day SOTA climb + Score-Latency Pareto frontier
│   ├── style.css & app.js                # Zero-dependency observatory UI (Light/Dark, EN/中文)
├── data/
│   ├── prism_data.json                   # Canonical verified dataset (single source of truth)
│   ├── Decision_Prism_Landscape_EN.xlsx  # 12-sheet formula-driven English Excel workbook
│   └── Decision_Prism_Landscape_ZH.xlsx  # 12-sheet formula-driven Chinese Excel workbook
├── docs/
│   ├── guide.en.md & guide.zh-CN.md      # Deep technical guide (math, RLCD, Jeva, D3, Kev, Laya, selection)
│   └── trends-2026-2027.{en,zh-CN}.md    # 12 evidence-tested trends & falsifiable 2027 calls
├── scripts/
│   ├── build_data.py                     # Canonical dataset builder
│   ├── build_excel.py                    # Reproducible EN + ZH Excel workbook generator
│   ├── build_svgs.py                     # Standalone SVG generator
│   └── validate.py                       # Integrity validator (JSON, Excel formulas, SVGs, HTML links)
├── EVIDENCE.md                           # Full source audit, commit pins & E1–U grading rules
├── CONTRIBUTING.md · CITATION.cff · LICENSE
```

Run locally with zero dependencies (Python 3.10+):

```bash
python3 -m http.server 8787
# Open http://127.0.0.1:8787/
python3 scripts/validate.py
```

---

## Citation & License

- Code & site assets: [MIT License](LICENSE). Documentation, diagrams, and compiled Excel datasets: CC-BY-4.0. All cited papers, models, and repositories retain their upstream licenses. See [EVIDENCE.md](EVIDENCE.md) and [CITATION.cff](CITATION.cff).
