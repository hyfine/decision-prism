# Evidence Ledger & Source Audit · 证据账本与来源审计

**Snapshot Date:** `2026-12-22 (UTC)`
**Repository:** [hyfine/decision-prism](https://github.com/hyfine/decision-prism)

Decision Prism enforces strict separation between **verified local code/configs**, **official publisher claims**, **independent third-party benchmarks**, **black-box hypotheses**, and **undisclosed internals**. Every claim in the web observatory, guides, and Excel workbooks follows this five-level rubric:

| Grade | Meaning | What It Can Support |
|---|---|---|
| **E1** | Local source code, config JSONs, safetensors manifests, or executed CPU checks | True tensor dimensions, attention mask logic, readout code paths, and parameter counts for the pinned revision |
| **E2** | Official arXiv papers, model cards, release blogs, and vendor API docs | Publisher disclosures and reported numbers (not independently re-run here) |
| **E3** | Independent leaderboards and third-party empirical audits | Cross-model comparative scores, ECE, latency, and failure modes under the stated test protocol |
| **H** | Black-box probing hypotheses or pedagogical abstractions | Mechanism hypotheses (e.g., Archer Hume's Jev probing) — never promoted to confirmed closed-source internals |
| **U** | Undisclosed, gated, or unverified | Explicitly left blank rather than guessed or extrapolated from peer models |

---

## 1. Live Upstream Snapshots Pinned on 2026-12-22

| Upstream Source | Pinned Revision / Timestamp | Scope Extracted | URL |
|---|---|---|---|
| **Jev Decision Index (Text 0.4.1)** | Space commit `3c7e6c3ed710f9995345da20ad86d1b8a20a3299` (`2026-12-21T21:32:54Z`) | 406 evaluated text models + **`Jev 1.16`** reference (`66.25` Full, up +6.01 vs `Jev 1.14` now at `#105`); `#1 Duumvir Decider (31B)` (`74.31`), `#2 REAX 1.5` (`74.03`, `62.0 ms`, Apache-2.0, supersedes `REAX 1.4`), `#27 Seligo2-31B` & `#32 H2O Lightning 27B v2.0` (tied `1.34%` ECE); Full = `0.60 × Private Same + 0.40 × Private New` on `1 × RTX PRO 6000` | https://huggingface.co/spaces/multimodalart/jev-decision-index |
| **Jev Decision Index (Vision 0.4)** | `generated_utc: 2026-12-21T21:31:41Z` | All 107 vision decision entrants (+3 since Dec 12); **new `#1` `JDI Decision 1.6 (27B)`** (`78.39` Full, **`0.99%` ECE** — first sub-1% ECE Vision leader), **new `#2` `sleabhac`** (`77.08`, Apache-2.0), `#3 Piccolo 27B VL` (`76.77`) | https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision |
| **awesome-decision-models** | Git commit `fdde282b909b06119873f405ee3bb0a898ddd125` (`2026-12-21T01:36:22Z`) | 328 categorized ecosystem items across 12 sections (+6 net since Dec 17: `Drex Max v2`, `Nace hosted MCP`, `nace-mcp`, `Drex command gate for Claude Code`, `drex-opencode`, `drex-pi`, `JevOss`) | https://github.com/AnotiaWang/awesome-decision-models |
| **TypeSafe AI `Jev 1.16` (LTSafe)** | Released `2026-12-16` | First LTSafe release (`jev-1.16.0`): 24-month guaranteed lifespan, 12-month deprecation notice, improved vision/long-context, explicit warning to re-verify probability thresholds on migration | https://docs.typesafe.ai/changelog |
| **Artificial Analysis Decision Index v2.1** | Verified `2026-12-18` | `Fastino GLiDE v1.3` (`79.14` → displayed `79`, `$142/1M` tasks, `351 ms`, `arXiv:2611.26509`), `Google Gemini Decision 2` (`78.63` → displayed `79`, Brier `0.14`, `123 ms`, `$341/1M`, clamp removed), `SubQ Snap 1.3` (`76.9`, `138 ms`, `393K` ctx), `Liquid d1.3-ultra` (`76.4`, active GA while legacy `d1/d1.1/d1-ultra` deprecated), `Base Labs Bison-1` (`75.9`, top open-weights AA) | https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index |
| **Live arXiv API (Dec 17–21, 2026 Wave)** | Verified `2026-12-22` | 10 newly added primary-source papers (`2611.26509` GLiDE, `2612.09244` Physician-Validated Clinical Rubric Grading, `2612.28106` DECIDE Calls, `2612.31084` One Model Two Speeds, `2612.33328` JevRerank, `2612.33819` Less Biased Judge Than Backbone?, `2612.33864` S1Skills 31×, `2612.34308` PACT Watermarking, `2612.34397` Slot-2 Position Bias, `2612.34670` BridgeJEV) | https://arxiv.org/ |
| **NVIDIA Nemotron-3.5-Decision-8B** | Released `2026-12-15` (`OpenMDW-1.1`) | 8.49B bidirectional Ministral-3 (`Nemotron-Labs-Diffusion-8B`) backbone, SFT on 19M decontaminated examples, 18.3 ms NVFP4 (56.53 Full DI 0.4.1 / 66 AA); model card explicitly flags **uncalibrated** confidence scores | https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 |
| **Cloudflare Clef 2** | Released `2026-12-11` (`Apache-2.0`) | `Qwen4-35B-A3B` MoE joint schema head over text/JSON + up to 32 images; DI 0.4.1 `61.73` Full vs `76.80` Public (ECE `3.17%`); $0.24/M on Workers AI | https://huggingface.co/Cloudflare/clef-2 |
| **Nace Drex Max v2** | Released `2026-12-11` (docs verified `2026-12-22`) | `$0.04/M` input, `$0` output, `262K` whole-request budget, text/JSON/images, official MCP & Claude Code/OpenCode/Pi command gates | https://console.nace.ai/docs/drex/reference/models |
| **Hugging Face Decision Models Explainer** | Published `2026-11-10` | `transformers.pipeline("decision")` interface standardization | https://huggingface.co/blog/decision |

---

## 2. Local E1 Source-Code Audits Incorporated

The following local repositories and technical audits from `infra/decision_model/` were inspected directly (without fabricating GPU re-runs or claiming full weights where Git LFS pointers exist):

1. **Jeva (`LiQiiiii/Jeva`, commit `e2104e0720`, arXiv:2610.18773v2 2026-10-18)**:
   - Verified `13,370,117` non-backbone core parameters (`2×2560×768` projections + 1-layer 8-head SwiGLU stack + 5 learned scalars), `normalize_state=false` / L2-normalized options, factorized null coverage gate, and discrepancy between full paper curriculum vs. simplified public trainer.
2. **vLLM Semantic Router (`vllm-project/semantic-router`, commit `d3d8f8bc11`) & D3 (`vllm-sr/d3`)**:
   - Verified 6-model Decision 3.0 manifest parameters (`0.595B` `d3-edge` to `26.09B` `d3`), partial non-causal full-attention (`48` causal Gated DeltaNet + `16` non-causal full-attention on `d3`; pruned `L,L,F,L,L,F,L,L,F,F,F,F` on `d3-edge`), FP32 `255×5120` code readout, and per-question batched sequence execution.
3. **Kev (`jaredpalmer/kev`, Kev 1.0)**:
   - Verified shared-prefix state + isolated question branches, `2.62M` pointer head, CUDA + Apple MLX serving, and distinction between frozen-base LoRA recipes (`0.8B/4B/9B`) vs. full fine-tune `Kev-27B v2`.
4. **Laya (`NandhaKishorM/laya`, v0.4.6)**:
   - Verified checkpoint script/language router (`ModernBERT-large` 421M EN + `mmBERT-base` 322M 100+ languages), question-type embedding + 2-layer decision Transformer, and cross-referenced against external audit `arXiv:2612.00235`.
5. **OpenJev-RLCD (`ZimmyGao/openjev-rlcd`, commit `22db40ad33`, arXiv:2609.38850)**:
   - Verified exact-enumeration unbiased estimator tests, Stage 1 pathwise Brier calibration vs. Stage 2 KL-anchored (`β=0.04`) LOO REINFORCE (`sf=0.3`), and confirmed rationales are still generated at inference.

---

## 3. Explicit Non-Claims & Boundaries

- **No independent GPU re-runs of 406 leaderboard models**: All Decision Index 0.4.1, Vision 0.4, and AA Decision Index v2.1 metrics are attributed to their pinned upstream snapshots in `data/upstream/`.
- **No claims on closed-source training recipes**: Internal architectures, base models, and exact loss functions of TypeSafe Jev, OpenAI GPT-6 Luna, Google Gemini Decision 1, and Inception Mercury Decide remain graded `U` where undisclosed.
- **Version discipline**: Legacy Decision Index 0.3.2 scores (20% public + 50% private same + 30% private new) are never mixed silently with 0.4.1 scores (60% private same + 40% private new).
