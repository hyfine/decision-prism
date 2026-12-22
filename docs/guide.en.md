# Frontier Decision Models · Deep Technical Guide (English)

> **Snapshot:** 2026-12-22 · [中文版技术指南](guide.zh-CN.md) · [Interactive Observatory ↗](https://hyfine.github.io/decision-prism/)

## 1. Formal Mathematical Interface

Given an input state $x$ (text, JSON, image, audio, video, or PDF), a typed question $q$, and an admissible candidate set $C = \{c_1, \dots, c_K\}$, a **closed-set decision model** outputs a probability vector on the $(K-1)$-simplex without autoregressive text decoding:

$$
p_\theta(k \mid x, q, C) \ge 0, \qquad \sum_{k=1}^K p_\theta(k \mid x, q, C) = 1.
$$

- **Choice**: categorical distribution over $K$ mutually exclusive options.
- **Noul** (called `predicate` in OpenAI Decisions API): truth probability $p(\mathrm{true} \mid x, q) \in (0, 1)$. Note that *Noul is NOT Null*.
- **Score**: categorical distribution over an ordered rubric $\{v_1 < \dots < v_K\}$; expected score is $\hat{s} = \sum_{k=1}^K v_k p_k$ (derived from the distribution, not a separate regression head).
- **Open-Set Null (Jeva, [arXiv:2610.18773v2](https://arxiv.org/abs/2610.18773v2))**: explicitly separates *answer availability* $\rho \in [0, 1]$ from *conditional preference* $q_k$:

$$
p_\perp = 1 - \rho, \qquad p_k = \rho \, q_k, \qquad p_\perp + \sum_{k=1}^K p_k = 1.
$$

### Key Distinctions
- **Type safety ≠ factual truth**: A constrained readout eliminates out-of-schema strings ("0% format error"), but a model can still be 99% confident on the wrong semantic option ([arXiv:2609.26758](https://arxiv.org/abs/2609.26758)).
- **Calibration ≠ single-item accuracy**: Calibration means that across the cohort of predictions where the model reports ~80% confidence, ~80% are empirically correct.

---

## 2. Four Core Readout Geometries

1. **Option-Token & Text-Likelihood Readout (`F1`)**:
   $$z_k = W_{\mathrm{LM}}[t_k]^\top h_{\mathrm{last}}, \qquad p_k = \mathrm{softmax}_k(z / T).$$
   Zero architectural surgery; essential fair baseline (SemIf, LitJev, SGLang `/v1/decisions`). Vulnerable to token priors and option-order bias.
2. **Pointer / Joint Schema Scorer (`F3`)**:
   $$z_k = \frac{(W_Q h_{\mathrm{decide}})^\top (W_K h_{c_k})}{\sqrt{d}}.$$
   Head parameters do not scale with label vocabulary (Kev `2.62M`, Strands Decider `~1M`, Cloudflare Clef joint schema transformer).
3. **Fixed-Slot FP32 Code Head + Partial Non-Causal (`F3 + F4`, vLLM-SR D3 / Perplexity)**:
   $$z = W_{\mathrm{code}} h_{\mathrm{last}}, \quad W_{\mathrm{code}} \in \mathbb{R}^{255 \times 5120}.$$
   In [vLLM-SR D3](https://huggingface.co/vllm-sr/d3) (`Qwen3.8-27B`, 48 causal Gated DeltaNet + 16 non-causal full-attention layers), lifting the causal mask on full-attention layers enriches state–option interaction, while keeping the `1.31M` readout in strict FP32. Trade-off: non-causal full-attention entangles state with question tokens, preventing naive cross-question KV prefix sharing.
4. **Independent Option Memory + State-Only Decision Stack (`F3`, Jeva-4B)**:
   $$z_0 = P_x E_\theta(x, \iota), \quad u_i = \mathrm{nrm}(P_o E_\theta(c_i)), \quad z_L = \mathrm{DecisionStack}(z_0, \{u_i\}), \quad s_i = z_L^\top u_i.$$
   Options are encoded independently of the query and of each other, yet the state $z_0 \to z_L$ attends over the entire option memory via a 1-layer 8-head SwiGLU stack (`13,370,117` non-backbone params, E1 verified). Result: exact permutation equivariance, arbitrary $K$, explicit null coverage $\rho = \sigma((\max_i s_i - b)/\tau_{\mathrm{cov}})$, and **27.98×** warm option-cache speedup.

---

## 3. Training & Calibration: Brier, OpenJev-RLCD, CORA, RLCDR & DM-PRM

### Brier Score Properness
$$L_{\mathrm{Brier}}(p, y) = \sum_{k=1}^K (p_k - y_k)^2, \qquad R_{\mathrm{Brier}} = 1 - L_{\mathrm{Brier}}.$$
For true conditional distribution $q$, $\mathbb{E}_{y \sim q}[L_{\mathrm{Brier}}(p, y)] = \sum_k (p_k - q_k)^2 + \sum_k q_k(1 - q_k)$, uniquely minimized at $p = q$.

### Two-Stage Calibrate-Then-Reinforce ([OpenJev-RLCD](https://arxiv.org/abs/2609.38850))
1. **Stage 1 (Calibrate readout)**: Sample $M$ on-policy rationales, read option distribution $u(r)$ after `Answer:`, and optimize proper score via pathwise gradient only (updates full backbone + head).
2. **Stage 2 (Reinforce reasoning)**: Starting from Stage 1, add REINFORCE (`sf_coef=0.3`) with leave-one-out baselines and a KL anchor (`β=0.04`) pinned to Stage 1.
- **Result on Qwen3-1.7B**: `GSM8K-Verify` 92.2% acc / 0.135 Brier / **81% Cov@5%** (vs. GRPO 19%); `MMLU-Pro` 47.7% / **28% Cov@20%** (vs. GRPO 0%).
- **Critical caveat**: OpenJev-RLCD still generates rationale tokens at deployment; it is **not** a zero-decode clone of Jev. Without the KL anchor, per-rationale RL collapses by turning off reasoning!

### Late-2026 Paradigm Shifts
- **UniJev & CORA ([arXiv:2610.25784](https://arxiv.org/abs/2610.25784))**: Tested 5 RLCD variants across text, image, and video — 4 of 5 worsened visual ECE. Separating SFT accuracy from bin-aligned supervised **CORA** calibration improved image & video calibration without RL instability.
- **RLCDR ([arXiv:2611.25135](https://arxiv.org/abs/2611.25135)) & DM-PRM ([arXiv:2611.27068](https://arxiv.org/abs/2611.27068))**: Inverted the loop — calibrated single-pass decision models now serve as reference-free RL rewards (matching answer-key training on MATH) and zero-shot process reward models (**+20 pts** on ALFWorld GRPO for a 1.5B policy).
- **Prefill-Time Scaling (`JevPTS`, [arXiv:2612.15110](https://arxiv.org/abs/2612.15110)) & Decision Sink ([arXiv:2612.16699](https://arxiv.org/abs/2612.16699))**: Repeating the complete `(state, question, options)` tuple inside a single forward pass lifts 29/32 scores with **zero generated tokens**; appending a single evidence-independent Decision Sink option cuts insufficient-evidence confident errors from **33–39% down to 2–4%**.
- **Finite-Sample Risk Guarantees (`Learn-then-Test`, [arXiv:2610.36311](https://arxiv.org/abs/2610.36311)) & Shared-Backbone Security ([arXiv:2612.11370](https://arxiv.org/abs/2612.11370))**: Point-estimate confidence thresholds violated promised accuracy in 147/190 evaluations (whereas Learn-then-Test held in 190/190), and decision models sharing a backbone with a vendor's flagship LLM act as cheap surrogates for jailbreaking and distilling that LLM.
- **Two-Speed Self-Distillation ([arXiv:2612.31084](https://arxiv.org/abs/2612.31084)), Slot-2 Bias ([arXiv:2612.34397](https://arxiv.org/abs/2612.34397)) & Action-Level Watermarking (`PACT`, [arXiv:2612.34308](https://arxiv.org/abs/2612.34308))**: A single LM can self-distill its own reasoning marginals into calibrated single-pass modes; judge audits uncover hidden slot-2 position bias (~20% item flips missed by primacy/recency checks, mitigated by 2-order averaging); and `PACT` enables ownership verification purely from downstream application actions.

---

## 4. Production Selection & Validation Matrix

| Workload | Recommended Route | Mandatory Pre-Prod Validation |
|---|---|---|
| **CPU / Edge / MCU (<35 ms)** | Laya / Gyra (`421M`), MediaPipe Decision Maker, `d3-edge` (`0.6B`), `Kev-0.8B`, `TinyDecide` (`10M`, 8 MB ESP32-S3) | Domain fine-tuning, order-permutation stability (avoid Laya zero-shot drift), local recalibration |
| **High-Accuracy Self-Hosted Text (GPU)** | `karpo-decision-31B` (94 ms), `Kestrel 27B v1` (`1.77%` ECE), `Strands Decider v2 31B`, `vLLM-SR d3-ultra`, `Nemotron-3.5-Decision-8B` (**18.3 ms** NVFP4) | Matched-backbone baseline check, subgroup ECE (**mandatory recalibration for Nemotron-3.5**), NVFP4/FP8 parity, p95 tail latency |
| **Multimodal (Image / Video / Audio / PDF)** | `Gemini Decision 2` (AA #1 @ **79**, 120–170 ms, 5 modalities), `Cloudflare Clef 2` (≤32 img), `Microsoft-Decision-1.1` (≤8 img), `Piccolo 27B VL`, `Decibel-30B` & `Dialog-DCN-1` (live audio) | Image prefix vs. suffix flip check ([2611.28535](https://arxiv.org/abs/2611.28535)), additivity check ([2611.30096](https://arxiv.org/abs/2611.30096)), public-vs-private gap audit |
| **Large Reusable Option Catalogs + Open-Set** | `Jeva-4B` (independent option K/V cache + null gate), `LightDecision-1` (MIT), `Decibel-30B` (128 options), `Decision Sink` ([2612.16699](https://arxiv.org/abs/2612.16699)) | Separate cold vs. warm cache latency, null AUROC operating point, clone-option & multi-label pile-up stress test ([2610.29217](https://arxiv.org/abs/2610.29217)) |
| **High-Consequence Agent Security / Tool Gates** | **System 1.5**: Fast System-1 + `Learn-then-Test` Gate $\tau$ + Short-CoT Escalation (`Granite Switch aLoRA`, `inkling-2`, `DeciderGraph`) + **Deterministic Sandbox** | 2-shot prompt injection audit ([2611.27679](https://arxiv.org/abs/2611.27679)), shared-backbone surrogate risk ([2612.11370](https://arxiv.org/abs/2612.11370)), Provenance Gate |
| **Enterprise Hosted API** | `Perplexity` ($0.01–$0.02/M), `Jev 1.14` / `MS-Decision-1.1` / `Liquid d1.3-ultra` ($0.042/M), `Gemini Decision 2` / `OpenAI Luna` ($0.10/M) | Pin exact model version, map `noul` vs. `predicate`, supply reference answers for judging ([2612.12159](https://arxiv.org/abs/2612.12159)), audit correlated-error fallback |

Minimum acceptance suite: **Accuracy × Brier/NLL × Subgroup ECE × Risk–Coverage Curve × Order/Clone Invariance × Adversarial Injection × p95/p99 Tail Latency × True TCO**.
