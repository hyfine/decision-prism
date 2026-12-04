# Evidence Ledger & Source Audit · 证据账本与来源审计

**Snapshot Date:** `2026-12-04 (UTC)`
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

## 1. Live Upstream Snapshots Pinned on 2026-12-04

| Upstream Source | Pinned Revision / Timestamp | Scope Extracted | URL |
|---|---|---|---|
| **Jev Decision Index (Text 0.4.1)** | Space commit `979dc721e2d52a5f7005739304116c199c5c7b73` (`2026-12-04T00:06:10Z`) | 363 evaluated text models + `Jev 1.14` reference; Full = `0.60 × Private Same + 0.40 × Private New`; latency on `1 × RTX PRO 6000` | https://huggingface.co/spaces/multimodalart/jev-decision-index |
| **Jev Decision Index (Vision 0.4)** | `generated_utc: 2026-12-03T18:03:37Z` | All 101 vision decision entrants across CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Moderation | https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision |
| **awesome-decision-models** | Git commit `ab006606fa` (`2026-12-04T01:28:55Z`) | 313 categorized ecosystem items across 12 sections (Hosted APIs, Open Models, Inference Techniques, Runtimes, SDKs, Apps, Demos, Agent Tools, Benchmarks, Papers, Articles, Related) | https://github.com/AnotiaWang/awesome-decision-models |
| **System One Models Newly Added** | Crawled `2026-12-03` (additions `2026-11-29` & `2026-12-03`) | 97 latest papers, regional/multimodal releases, and runtime integrations (`RLCDR`, `DM-PRM`, `One Offset`, `Fast Decisions Hidden Risks`, `Jeveration`, `inkling-2`, `Granite Switch`, `Qwen-Audio-3.1-Jev`, `Optio-Audio-Jev`) | https://system-one-models.com/new/ |
| **Artificial Analysis Decision Index v2.1** | Verified `2026-12-02` | 27 decision models + LLM references (Claude Haiku 5.5 vs `Liquid d1.3-ultra`, `Bison 31B`, `Microsoft-Decision-1.1`, `Gemini Decision 1`) | https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index |
| **Hugging Face Decision Models Explainer** | Published `2026-11-10` | `transformers.pipeline("decision")` interface standardization | https://huggingface.co/blog/decision |
| **Google Gemini Decisions API** | Published `2026-11-11` | `gemini-decision-1` 5-modality, 262K context, up to 1,000 Qs/call, $0.10/M input | https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/ |
| **Microsoft-Decision-1.1 GA** | Published `2026-11-17` | Gemma-4-26B-A4B MoE, up to 8 images, AA DI v2.1 = 68, $0.042/M Global Standard | https://commandline.microsoft.com/microsoft-decision-model-ga/ |
| **Decision Model API Vendor Audit** | Verified `2026-11-18` | Cross-vendor pricing, GA/Beta contract comparison (`noul` vs `predicate`) | https://jev101.org/decision-model-api |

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

- **No independent GPU re-runs of 363 leaderboard models**: All Decision Index 0.4.1, Vision 0.4, and AA Decision Index v2.1 metrics are attributed to their pinned upstream snapshots.
- **No claims on closed-source training recipes**: Internal architectures, base models, and exact loss functions of TypeSafe Jev, OpenAI GPT-6 Luna, Google Gemini Decision 1, and Inception Mercury Decide remain graded `U` where undisclosed.
- **Version discipline**: Legacy Decision Index 0.3.2 scores (20% public + 50% private same + 30% private new) are never mixed silently with 0.4.1 scores (60% private same + 40% private new).
