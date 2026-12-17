# Evidence Ledger & Source Audit · 证据账本与来源审计

**Snapshot Date:** `2026-12-17 (UTC)`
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

## 1. Live Upstream Snapshots Pinned on 2026-12-17

| Upstream Source | Pinned Revision / Timestamp | Scope Extracted | URL |
|---|---|---|---|
| **Jev Decision Index (Text 0.4.1)** | Space commit `bc93d1d519daa7151ea620382197a748a0c63481` (`2026-12-15T16:03:45Z`) | 383 evaluated text models + `Jev 1.14` reference (added `Nemotron-3.5-Decision-8B`, `clef-2`, `GS1`, `VLX-Decide`, `Solon 1.0`, `Kestrel 27B`, `Meteor-27B`); Full = `0.60 × Private Same + 0.40 × Private New`; latency on `1 × RTX PRO 6000` | https://huggingface.co/spaces/multimodalart/jev-decision-index |
| **Jev Decision Index (Vision 0.4)** | `generated_utc: 2026-12-12T11:17:16Z` | All 104 vision decision entrants (+3 since Dec 3: `Cerno-VL 4B/2B`, `Evo Decision Vision 4B`) across CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Moderation | https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision |
| **awesome-decision-models** | Git commit `528922b7d29bf1daac9714051565cc030b4c5f1d` (`2026-12-17T06:41:44Z`) | 322 categorized ecosystem items across 12 sections (+9 net since Dec 4: `Decision Models`, `Inola Decider`, `Inola Decider Open`, `GS1`, `Gyra`, `DecisionGator`, `decision-cascade`, `Decision Model Leaderboard`, `CogJev`) | https://github.com/AnotiaWang/awesome-decision-models |
| **System One Models Newly Added** | Crawled `2026-12-17` (additions through `2026-12-13`, 47 entries in last 7 days) | Newly verified Dec 2026 arXiv papers (`JevPTS` `2612.15110`, `Decision Sink` `2612.16699`, `DeciderGraph` `2612.12067`, `Careful with your Decisions` `2612.11370`, `Lenient Judges` `2612.12159`, `Question-Bottleneck Scoring` `2612.15884`, `gwskills` `2612.10543`, `Trust a Jev Probability` `2612.07552`) & open models (`Clef 2`, `VLX-Decide`, `LightDecision-1`, `Decibel`, `Dialog-DCN-1`, `aiXdecision-4B`, `MANTA`, `TinyDecide`) | https://system-one-models.com/new/ |
| **Google Gemini Decision 2** | Published `2026-12-15` | Ties for #1 on AA Decision Index v2.1 at **79** (+13 pts vs v1), 120–170 ms E2E latency, 256K–262K ctx, 5 modalities (Text, Image, Audio, Video, PDF), $0.10/M input · $0 output | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/ |
| **NVIDIA Nemotron-3.5-Decision-8B** | Released `2026-12-15` (`OpenMDW-1.1`) | 8.49B bidirectional Ministral-3 (`Nemotron-Labs-Diffusion-8B`) backbone, SFT on 19M decontaminated examples, 18.3 ms NVFP4 (56.53 Full DI 0.4.1 / 66 AA); model card explicitly flags **uncalibrated** confidence scores | https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 |
| **Cloudflare Clef 2** | Released `2026-12-11` (`Apache-2.0`) | `Qwen4-35B-A3B` MoE joint schema head over text/JSON + up to 32 images; DI 0.4.1 `61.73` Full vs `76.80` Public (ECE `3.17%`); $0.24/M on Workers AI | https://huggingface.co/Cloudflare/clef-2 |
| **Artificial Analysis Decision Index v2.1** | Verified `2026-12-15` | 28+ decision models + LLM references (`Gemini Decision 2` tied #1 at 79, `Liquid d1.3-ultra` 76.4, `Bison 31B` 73.3, `Perplexity v1.3` 70, `MS-Decision-1.1` 68, `Nemotron-3.5-8B` 66, `Jev 1.14` 66 @ 92 ms) | https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index |
| **Microsoft-Decision-1.1 GA** | Published `2026-11-17` | Gemma-4-26B-A4B MoE, up to 8 images, AA DI v2.1 = 68, $0.042/M Global Standard | https://commandline.microsoft.com/microsoft-decision-model-ga/ |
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

- **No independent GPU re-runs of 383 leaderboard models**: All Decision Index 0.4.1, Vision 0.4, and AA Decision Index v2.1 metrics are attributed to their pinned upstream snapshots in `data/upstream/`.
- **No claims on closed-source training recipes**: Internal architectures, base models, and exact loss functions of TypeSafe Jev, OpenAI GPT-6 Luna, Google Gemini Decision 1, and Inception Mercury Decide remain graded `U` where undisclosed.
- **Version discipline**: Legacy Decision Index 0.3.2 scores (20% public + 50% private same + 30% private new) are never mixed silently with 0.4.1 scores (60% private same + 40% private new).
