#!/usr/bin/env python3
"""
Build the canonical bilingual dataset for Decision Prism:
  data/prism_data.json

Sources combined (all verified and pinned):
  1. Local /Users/hyfine/code/infra/decision_model/technical_docs (evidence grades E1-E3/H/U, deep architecture audits)
  2. Live Jev Decision Index 0.4.1 (2026-12-04T00:06:10Z, commit 979dc721e2) & Vision Index 0.4 (2026-12-03T18:03:37Z)
  3. Live AnotiaWang/awesome-decision-models (2026-12-04T01:28:55Z, commit ab006606fa, 313 items)
  4. Verified Dec 2026 web sources: Artificial Analysis Decision Index v2.1, Gemini Decisions API,
     Microsoft-Decision-1.1 GA, OpenAI Decisions API (GPT-6 Luna), Hugging Face Decision Models Blog,
     and Nov-Dec 2026 arXiv frontier papers.
"""
import json
import os
from datetime import datetime, timezone

ROOT = "/Users/hyfine/code/infra/decision_model/decision-prism"
TMP = "/tmp/dm_research"

def fmt_params(p):
    if not p:
        return "Undisclosed"
    if p >= 1e9:
        return f"{p/1e9:.2f}B"
    if p >= 1e6:
        return f"{p/1e6:.1f}M"
    return str(p)

def load_live_indices():
    with open(os.path.join(TMP, "index.json")) as f:
        idx = json.load(f)
    with open(os.path.join(TMP, "vision.json")) as f:
        vis = json.load(f)
    with open(os.path.join(TMP, "awesome_parsed.json")) as f:
        aw = json.load(f)
    return idx, vis, aw

def extract_text_leaderboard(idx):
    models = idx.get("models", [])
    ranked = [m for m in models if (m.get("scores") or {}).get("balanced_skill") is not None]
    ranked.sort(key=lambda m: m["scores"]["balanced_skill"], reverse=True)

    # Also build Jev 1.14 reference row
    jev = idx.get("jev") or {}
    jev_sc = jev.get("scores") or {}
    jev_lat = jev.get("latency") or {}
    jev_cal = jev.get("calibration") or {}
    jev_row = {
        "rank": None,
        "is_reference": True,
        "engine": "jev-1.14.0",
        "name": jev.get("name", "Jev 1.14"),
        "org": "TypeSafe AI",
        "full_score": jev_sc.get("balanced_skill"),
        "public_score": jev_sc.get("public_skill"),
        "raw_score": jev_sc.get("balanced_raw"),
        "ece_pct": round(jev_cal["ece"] * 100, 2) if jev_cal.get("ece") is not None else None,
        "brier": round(jev_cal["brier"], 4) if jev_cal.get("brier") is not None else None,
        "median_ms": jev_lat.get("median"),
        "p95_ms": jev_lat.get("p95"),
        "kind": "hosted API",
        "technique": "undisclosed (hosted)",
        "base_model": "Undisclosed",
        "served_params": None,
        "params_label": "Undisclosed",
        "url": "https://docs.typesafe.ai/models",
        "note": "Hosted API reference row (network RTT latency, not local GPU wall time)."
    }

    # Include top 80 + notable smaller/iconic open models so Laya, Kev, d3-edge, Clef etc. are all present
    notable_engines = {
        "vllm-sr-d3", "vllm-sr-d3-ultra", "vllm-sr-d3-turbo-v11", "vllm-sr-d3-flash",
        "vllm-sr-d3-mini", "vllm-sr-d3-nano", "vllm-sr-d3-lite", "vllm-sr-d3-edge",
        "decider-31b", "linne-oak-1.0", "sieve-31b-v4", "bobcat-1.3",
        "pplx-decider-v1.3", "pplx-decider-v1.2", "pplx-decider-v1.1-27b", "pplx-decider-flash-v1.3",
        "kev-27b", "kev-9b-v2", "kev-4b-r10", "kev-0.8b-r15",
        "clef", "clef-flash", "clef-omni", "laya", "strands-decider-v2-31b",
        "darwin-27b-rsi-decision", "morj-1.0.1", "anyjev-l0-gemma-4-31b",
        "h2o-lightning-31b-v1.3.0", "h2o-lightning-e4b-v1.0.1", "nimble-v4-max-v4.1",
    }

    rows = []
    seen = set()
    for i, m in enumerate(ranked, 1):
        eng = m.get("engine", "")
        if i <= 80 or eng in notable_engines or any(k in eng.lower() for k in ["laya", "kev-", "clef", "d3-", "jev-"]):
            if eng in seen:
                continue
            seen.add(eng)
            meta = m.get("meta") or {}
            sc = m.get("scores") or {}
            cal = m.get("calibration") or {}
            lat = m.get("latency") or {}
            org_obj = meta.get("org")
            org = org_obj.get("name") if isinstance(org_obj, dict) else (org_obj or "Community")
            sp = meta.get("served_params")
            rows.append({
                "rank": i,
                "is_reference": False,
                "engine": eng,
                "name": m.get("name"),
                "org": org,
                "full_score": round(sc["balanced_skill"], 2) if sc.get("balanced_skill") is not None else None,
                "public_score": round(sc["public_skill"], 2) if sc.get("public_skill") is not None else None,
                "raw_score": round(sc["balanced_raw"], 2) if sc.get("balanced_raw") is not None else None,
                "ece_pct": round(cal["ece"] * 100, 2) if cal.get("ece") is not None else None,
                "brier": round(cal["brier"], 4) if cal.get("brier") is not None else None,
                "median_ms": round(lat["median"], 1) if lat.get("median") is not None else None,
                "p95_ms": round(lat["p95"], 1) if lat.get("p95") is not None else None,
                "kind": meta.get("kind") or "unknown",
                "technique": meta.get("technique_name") or meta.get("technique") or "unknown",
                "base_model": meta.get("base_model") or "Multi / Undisclosed",
                "served_params": sp,
                "params_label": fmt_params(sp),
                "url": meta.get("model_url") or meta.get("code_url") or meta.get("base_url") or "https://huggingface.co/spaces/multimodalart/jev-decision-index",
            })

    # Summary stats across ALL 363 models
    from collections import Counter
    all_scores = [m["scores"]["balanced_skill"] for m in ranked]
    base_counts = Counter((m.get("meta") or {}).get("base_model") or "Other/Multi" for m in models).most_common(10)
    kind_counts = Counter((m.get("meta") or {}).get("kind") or "unknown" for m in models).most_common(10)
    tech_counts = Counter((m.get("meta") or {}).get("technique_name") or (m.get("meta") or {}).get("technique") or "unknown" for m in models).most_common(10)

    return {
        "edition": idx["suite"].get("label", "Decision Index 0.4.1"),
        "commit": "979dc721e2d52a5f7005739304116c199c5c7b73",
        "snapshot_utc": "2026-12-04T00:06:10Z",
        "total_models": len(models),
        "requests": idx["suite"].get("requests", 110201),
        "panel_benchmarks": idx["suite"].get("panel", 37),
        "formula": "0.60 × Private Same-Skills + 0.40 × Private New-Domains (equated to public scale via untuned stock models; public benchmarks shown alongside with 0% weight in Full).",
        "hardware": idx["suite"].get("hardware", "1 x NVIDIA RTX PRO 6000"),
        "median_score": round(sorted(all_scores)[len(all_scores)//2], 2),
        "top_score": round(all_scores[0], 2),
        "jev_reference": jev_row,
        "base_distribution": [{"base": k, "count": v} for k, v in base_counts],
        "kind_distribution": [{"kind": k, "count": v} for k, v in kind_counts],
        "technique_distribution": [{"technique": k, "count": v} for k, v in tech_counts],
        "rows": rows
    }

def extract_vision_leaderboard(vis):
    entrants = vis.get("entrants") or []
    entrants_sorted = sorted(entrants, key=lambda x: x.get("full") if x.get("full") is not None else -1, reverse=True)
    rows = []
    for i, e in enumerate(entrants_sorted, 1):
        org_obj = e.get("org")
        org = org_obj.get("name") if isinstance(org_obj, dict) else (org_obj or "Community")
        cal = e.get("cal") or {}
        ece = cal.get("ece") if isinstance(cal, dict) else None
        rows.append({
            "rank": i,
            "engine": e.get("engine"),
            "name": e.get("name"),
            "org": org,
            "full_score": round(e["full"], 2) if e.get("full") is not None else None,
            "public_score": round(e["pub"], 2) if e.get("pub") is not None else None,
            "private_score": round(e["priv"], 2) if e.get("priv") is not None else None,
            "ece_pct": round(ece * 100, 2) if ece is not None else None,
            "ms_row": round(e["ms_row"], 1) if e.get("ms_row") is not None else None,
            "kind": e.get("kind") or "unknown",
            "base_model": e.get("base") or "Undisclosed",
            "params_label": fmt_params(e.get("params")),
            "url": e.get("url") or "https://huggingface.co/spaces/multimodalart/jev-decision-index?mode=vision",
            "caveat": e.get("caveat") or ""
        })
    return {
        "edition": f"Vision Decision Index {vis.get('edition', '0.4')}",
        "snapshot_utc": vis.get("generated_utc", "2026-12-03T18:03:37Z"),
        "total_models": len(rows),
        "top_score": rows[0]["full_score"] if rows else None,
        "rows": rows
    }

def build_canonical():
    idx, vis, aw = load_live_indices()
    text_lb = extract_text_leaderboard(idx)
    vision_lb = extract_vision_leaderboard(vis)

    # 8 Canonical Method Families (F1-F8) from technical_docs + Dec 2026 synthesis
    families = [
        {
            "id": "F1",
            "code": "F1 · Option-Token & Text-Likelihood Readout",
            "code_zh": "F1 · 候选 Token 与文本似然读出",
            "axis_readout": "LM Head rows / Teacher-forced option text",
            "axis_learning": "Training-free or SFT / CE",
            "axis_execution": "Prefill-only (1 pass per Q or batched)",
            "formula": "p_k = softmax_k( W_LM[t_k]^T h_last / T )",
            "en_summary": "Reads logits of single-token option codes (A, B, C...) or teacher-forced multi-token candidate strings directly from the language model head without decoding text. Serves as the essential zero-cost baseline and powers top fine-tuned 31B models.",
            "zh_summary": "直接读取语言模型词表头在最后位置对单 token 选项码（A/B/C）或 teacher-forced 候选文本的 logits 并重归一化，彻底省去文本解码。既是免训练的强基线，也是众多 31B 微调榜首模型的主流读出接口。",
            "pros_en": "Zero architectural surgery; retains full pretrained world knowledge; works with stock vLLM / SGLang.",
            "pros_zh": "无需改造网络结构；完整保留预训练知识；原生兼容 vLLM / SGLang。",
            "limits_en": "Token prior & positional bias; closed-set normalization forces probability mass even when all options are wrong; sensitive to clone options.",
            "limits_zh": "存在字母先验与位置偏置；闭集归一化在所有选项皆错时仍强行分配概率；对同义克隆选项敏感。",
            "exemplars": ["SemIf", "LitJev", "Decider-31B", "Linne Oak 1.0", "SGLang /v1/decisions", "Tev1", "Vev"]
        },
        {
            "id": "F2",
            "code": "F2 · Bidirectional Encoder & Dynamic Label Scorer",
            "code_zh": "F2 · 双向编码器与动态标签打分器",
            "axis_readout": "Marker / cross-attention scorer on encoder",
            "axis_learning": "Soft CE / Gaussian PG / Task-conditioned CE",
            "axis_execution": "Single-pass bidirectional encoder (CPU/Edge friendly)",
            "formula": "h_k = f_theta([x; q; c_k]),  s_k = w^T h_k + b",
            "en_summary": "Uses compact bidirectional encoders (ModernBERT, mmBERT, DeBERTa-v3) to encode state, question, and dynamic labels jointly in milliseconds on CPU, Apple Neural Engine, or mobile devices.",
            "zh_summary": "基于轻量双向编码器（ModernBERT、mmBERT、DeBERTa-v3）联合编码状态、问题与动态标签，可在 CPU、Apple 神经引擎或端侧实现毫秒级单次前向决策。",
            "pros_en": "Sub-10ms to 33ms latency; runs on laptops/CoreML/ONNX/MediaPipe; naturally bidirectional.",
            "pros_zh": "5–33 ms 极低时延；可跑在笔记本/CoreML/ONNX/MediaPipe；天然双向注意力。",
            "limits_en": "Weaker world knowledge & multi-step reasoning than 27B–31B decoders; independent audits (arXiv:2612.00235) found severe order sensitivity & miscalibration on unadapted out-of-domain tasks.",
            "limits_zh": "世界知识与复杂推理弱于 27B–31B 解码器；独立审计（arXiv:2612.00235）揭示部分模型跨顺序一致性仅 28% 且自带温度可能恶化校准。",
            "exemplars": ["Laya (421M/322M)", "GLiNER2.5-Decide", "Phocinae-Largha-150M", "WaterSheep", "Chinese-Jev", "MediaPipe Decision Maker"]
        },
        {
            "id": "F3",
            "code": "F3 · Pointer, Fixed-Code & Independent Option-Memory Heads",
            "code_zh": "F3 · Pointer、固定槽位与独立候选记忆头",
            "axis_readout": "Shared bilinear pointer / 255-slot FP32 head / State-only cross-attn mixer",
            "axis_learning": "CE / Factorized coverage+candidate CE",
            "axis_execution": "Option-scalable; Jeva enables 2-level option K/V cache",
            "formula": "z_L = DecisionStack(z_0, {u_i}),  p_perp = 1 - rho,  p_k = rho * q_k",
            "en_summary": "Replaces the huge vocabulary LM head with a compact decision head: either a fixed-slot FP32 matrix (D3's 255×5120 = 1.3M), a dynamic pointer head (Kev, Strands), a joint schema transformer (Clef), or Jeva's independent option memory + state-only mixer with explicit null coverage.",
            "zh_summary": "去除庞大的全词表 LM head，改用紧凑决策头：如固定 255 槽位 FP32 矩阵（D3，1.3M）、动态 Pointer 头（Kev、Strands）、联合 Schema 头（Clef），或 Jeva 的“独立候选记忆 + 仅更新状态的决策栈 + 显式 Null 覆盖门”。",
            "pros_en": "Decouples head size from vocabulary; Jeva proves exact permutation equivariance, arbitrary K scalability, explicit null awareness, and 27.98x warm-cache reuse.",
            "pros_zh": "决策头与词表解耦；Jeva 从结构上保证精确置换等变性、动态 K 扩展、显式无答案（Null）感知与高达 27.98× 的候选热缓存复用。",
            "limits_en": "Requires custom runtime/weights instead of drop-in chat serving; independent option encoding trades token-level cross-attention for cacheability.",
            "limits_zh": "需配套自定义运行时，无法直接复用通用对话引擎；独立候选编码以牺牲部分 token 级细粒度交互换取跨请求复用。",
            "exemplars": ["Jeva-4B", "vLLM-SR D3", "Kev 1.0 (0.8B-27B)", "Strands Decider", "Cloudflare Clef", "Optio-Audio-Jev"]
        },
        {
            "id": "F4",
            "code": "F4 · Attention Mask Surgery: Shared-Prefix Tree & Partial Non-Causal",
            "code_zh": "F4 · 注意力掩码改造：共享前缀树与局部非因果化",
            "axis_readout": "Paired with F1 or F3",
            "axis_learning": "Full FT / LoRA / Training-free tree mask",
            "axis_execution": "Shared-state parallel branches OR bidirectional full-attn layers",
            "formula": "mask(l) = FullNonCausal if l in FullAttn else CausalDeltaNet",
            "en_summary": "Modifies attention topology inside decoder backbones: (a) Shared-prefix tree masks isolate parallel questions/options while encoding state once (Kev, Flide, Tree-Attention order invariance); (b) Partial non-causal lifts the causal mask on full-attention layers while keeping Gated DeltaNet causal (D3, Perplexity v1.1-v1.3, Linne Oak).",
            "zh_summary": "改造解码器内部注意力拓扑：(a) 共享前缀树掩码让状态只编码一次、各问题/选项分支并行隔离（Kev、Flide、树注意力顺序不变性）；(b) 局部非因果化仅在 full-attention 层解除因果掩码，保留线性层因果扫描（D3、Perplexity v1.1–v1.3、Linne Oak）。",
            "pros_en": "Partial non-causal dramatically improves option-state interaction; tree attention yields near-exact order invariance (≤1.1 pt delta) even without retraining.",
            "pros_zh": "局部非因果化显著增强候选与状态交互；树注意力即使免训练也可将选项顺序敏感度压至 ≤1.1 分。",
            "limits_en": "Non-causal full-attention entangles state with question tokens, breaking naive cross-question KV prefix reuse.",
            "limits_zh": "非因果 full-attention 会使状态表示受问题影响，破坏简单的跨问题 KV 前缀复用合法性。",
            "exemplars": ["vLLM-SR D3 / d3-ultra", "Perplexity Decider v1.1–v1.3", "Linne Oak 1.0", "Intern-Decision", "Flide", "Tree-Attention (2611.31174)"]
        },
        {
            "id": "F5",
            "code": "F5 · Proper-Scoring Training, RLCD, CORA & Contrastive Curation",
            "code_zh": "F5 · 严格适当评分训练、RLCD、CORA 与反事实数据策展",
            "axis_readout": "Any (F1–F4)",
            "axis_learning": "Brier / Log proper scores, 2-stage RLCD, CORA, RLCDR, Contrastive pairs, Model Soup",
            "axis_execution": "Single-pass OR rationale-then-readout",
            "formula": "L_Brier = sum_k (p_k - y_k)^2,   R = 1 - L_Brier  (strictly proper)",
            "en_summary": "Training objectives designed so truthful conditional probabilities are uniquely optimal: TypeSafe's closed RLCD narrative, OpenJev-RLCD's transparent 2-stage calibrate-then-reinforce, UniJev's CORA (bin-level empirical reliability alignment), RLCDR (decision judge as reference-free RL reward), Nimble's counterfactual data curation, and RSI-Jev weight soups.",
            "zh_summary": "使真实条件概率成为唯一最优解的训练范式：TypeSafe 的闭源 RLCD、OpenJev-RLCD 公开的两阶段“先校准后强化”、UniJev 的 CORA（按置信度分箱对齐经验准确率）、RLCDR（决策判官作为无参考 RL 奖励）、Nimble 反事实最小编辑数据构造及权重汤。",
            "pros_en": "Brier/log scores penalize overconfident errors; CORA improves visual ECE without RL instability; RLCDR eliminates ground-truth answer keys in RL.",
            "pros_zh": "Brier/对数评分严惩高置信错答；CORA 无需 RL 即可显著压低视觉 ECE；RLCDR 让数学 RL 摆脱标准答案依赖。",
            "limits_en": "Using Brier loss alone does NOT equal full RLCD; UniJev showed 4 of 5 RLCD variants actually worsened image/video ECE; 'One Offset, Many Models' (2611.39674) revealed a single constant offset explains much open fine-tune gain.",
            "limits_zh": "仅用 Brier loss 不等于复现 RLCD；UniJev 发现 5 种 RLCD 变体中有 4 种恶化了视觉 ECE；arXiv:2611.39674 指出大量开源微调收益主要来自单一常量偏移。",
            "exemplars": ["OpenJev-RLCD", "UniJev (CORA)", "RLCDR (2611.25135)", "TypeSafe Jev (RLCD)", "Nimble", "RSI-Jev", "DM-PRM"]
        },
        {
            "id": "F6",
            "code": "F6 · Post-Hoc Calibration, Permutation Debiasing & Ensembles",
            "code_zh": "F6 · 后置校准、置换去偏与多视角融合",
            "axis_readout": "Logit / Probability post-processing",
            "axis_learning": "Held-out NLL temperature T(K), label-free prior debias, multi-model averaging",
            "axis_execution": "R-pass rotation / dual-read / multi-model ensemble",
            "formula": "p_bar = (1/R) sum_r P_r^-1 softmax( f(x, q, P_r C) / T(K) )",
            "en_summary": "Improves probability reliability and eliminates slot bias at inference via option-count-dependent temperature scaling T(K), cyclic/reverse permutation averaging, log-prob prior debiasing (AnyJev L0), multi-reader fusion (TetraJev), or multi-model ensembling (REAX 1.4 leading Decision Index 0.4.1 at 74.78).",
            "zh_summary": "在推理阶段通过按选项数调温 T(K)、正反/循环置换平均、无标签先验去偏（AnyJev L0）、多视角融合（TetraJev）或单卡多模型集成（REAX 1.4，以 74.78 登顶 Decision Index 0.4.1）提升可靠性并消除槽位偏置。",
            "pros_en": "Immediate accuracy & ECE gains; permutation averaging cuts image-suffix & order flips; REAX 1.4 reaches 1.86% ECE at #1 rank.",
            "pros_zh": "立竿见影地提升准确率与 ECE；置换平均有效缓解顺序与图像位置翻转；REAX 1.4 以 1.86% ECE 排名第一。",
            "limits_en": "Multiplies latency/memory (REAX 1.4 serves 88.6B params); label-free debiasing is NOT true calibration (AnyJev L0 ECE 24.03%); DecisionReplay shows 72% of models fail on the exact same wrong option.",
            "limits_zh": "成倍增加延迟或显存（REAX 1.4 服务 88.6B 参数）；无标签去偏不等于真实校准（AnyJev L0 ECE 高达 24.03%）；DecisionReplay 表明 72% 模型会在同一错误选项上集体出错。",
            "exemplars": ["REAX 1.4", "Duumvir Decider", "Decider-31B NVFP4", "AnyJev L0", "TetraJev", "MORJ 1.0.1", "Cerno"]
        },
        {
            "id": "F7",
            "code": "F7 · Adaptive Compute & 'System 1.5' Escalation",
            "code_zh": "F7 · 自适应算力与 System 1.5 分级升级",
            "axis_readout": "Early-exit / Confidence-gated escalation to reasoning",
            "axis_learning": "Detached exit heads / Conformal risk control / CISPO / AutoThink",
            "axis_execution": "Fast single-pass by default; conditional 2nd pass, loop depth, or CoT",
            "formula": "min E[task_loss] + lambda * E[compute_cost],  escalate if max(p) < tau",
            "en_summary": "Bridges System 1 speed and System 2 deliberation: adaptive second reading on uncertain items (Decider-31B), detached early-exit layers (RSI-Jev), looped-transformer adaptive depth with conformal risk control (inkling-2-mini-decision), diffusion-drafted reasoning (Jeeves), or confidence-triggered CoT (Wald-4B, StartLux AutoThink, P(Yes) test-time search).",
            "zh_summary": "打通 System 1 极速与 System 2 深思的桥梁：不确定时反序二读（Decider-31B）、中间层早退（RSI-Jev）、循环 Transformer 自适应深度+共形风险控制（inkling-2-mini-decision）、扩散草稿推理（Jeeves）或低置信触发 CoT（Wald-4B、StartLux AutoThink、P(Yes) 测试时搜索）。",
            "pros_en": "Recovers reasoning & prompt-injection defense (Too Fast to Doubt shows small CoT blocks 81% injection) while keeping median latency low.",
            "pros_zh": "在保持低中位时延的同时恢复复杂推理与防提示注入能力（Too Fast to Doubt 表明少量 CoT 即可拦截 81% 的两样本注入攻击）。",
            "limits_en": "Must report escalation rate and p95/p99 tail latency — fast-path median hides real SLA cost; escalation fails if confidence itself is uncalibrated.",
            "limits_zh": "必须报告升级比例与 p95/p99 尾延迟——仅看快路径中位数会掩盖真实 SLA 成本；若置信度本身失校准，门控就会失效。",
            "exemplars": ["inkling-2-mini-decision (System 1.5)", "Decider-31B", "Jeeves (CISPO)", "Wald-4B", "StartLux AutoThink", "RSI-Jev", "P(Yes) Search"]
        },
        {
            "id": "F8",
            "code": "F8 · Cost-Sensitive Selective Decisions, Multimodal & Control Systems",
            "code_zh": "F8 · 成本敏感选择性决策、全模态扩展与系统路由层",
            "axis_readout": "Expected score / Abstention gate / Span Locate / Audio-Vision-Video",
            "axis_learning": "CDF ordinal loss, Conformal thresholds, Cost-matrix decision theory",
            "axis_execution": "Production control plane, RAG reranking, agent guardrails, aLoRA hot-swap",
            "formula": "tau* = C_FP / (C_FP + C_FN),   s_hat = sum_k v_k p_k",
            "en_summary": "Translates calibrated probabilities into risk-bounded engineering actions: Bayes-optimal cost thresholds, explicit abstention/human escalation (Narrow Decision Models), multimodal pipelines across image/video/audio/PDF (Gemini Decision 1, D3, Qwen-Audio-3.1-Jev, Jeveration), KV-sharing aLoRA hot-swap (IBM Granite Switch), and programmable agent routers (vLLM-SR, NVIDIA Switchyard, OpenInference).",
            "zh_summary": "将校准概率转化为风险受控的工程动作：贝叶斯最优代价阈值、显式拒答与人工升级（Narrow Decision Models）、图文音视频 PDF 全模态决策（Gemini Decision 1、D3、Qwen-Audio-3.1-Jev、Jeveration）、共享 KV 热插拔 aLoRA（IBM Granite Switch）及可编程路由控制面（vLLM-SR、NVIDIA Switchyard、OpenInference）。",
            "pros_en": "10–75× cheaper than LLM judges on closed criteria; matches commercial rerankers at 20–45% cost (2611.35121); lifts GRPO on ALFWorld by +20 pts as zero-shot PRM (2611.27068).",
            "pros_zh": "在封闭准则上比 LLM Judge 便宜 10–75×；以 20–45% 成本媲美商用重排器（2611.35121）；零样本作为 PRM 将 ALFWorld GRPO 提升 20+ 分（2611.27068）。",
            "limits_en": "Never replaces deterministic authorization/sandboxes (Cisco skill-scanner saw 0.25–0.31 AUC on malicious skills; 2611.38709 found 1,359 vulnerabilities in 523 apps).",
            "limits_zh": "绝不能替代确定性权限边界与沙箱（Cisco skill-scanner 在恶意技能检测仅 0.25–0.31 AUC；2611.38709 在 523 个应用中发现 1,359 处安全漏洞）。",
            "exemplars": ["vLLM Semantic Router", "Gemini Decision 1", "Microsoft-Decision-1.1", "IBM Granite Switch", "Narrow Decision Models", "Qwen-Audio-3.1-Jev", "Jeveration", "NVIDIA Switchyard"]
        }
    ]

    # Hosted Commercial APIs (verified up to 2026-12-04)
    hosted_apis = [
        {
            "vendor": "TypeSafe AI",
            "model": "Jev 1.14 (jev-1.14.0)",
            "status": "GA (launched 2026-09-15; v1.14 on 2026-10-14)",
            "status_zh": "正式商用 GA（2026-09-15 首发；10-14 发布 v1.14）",
            "input_price": "$0.042 / 1M tok",
            "output_price": "Free ($0)",
            "context": "64K req / 32K Q",
            "primitives": "noul / choice / score / locate (bbox)",
            "modalities": "Text, JSON, Image (PNG/JPEG)",
            "base_open": "Closed (Base/Loss U; branded RLCD)",
            "latency_note": "70–270 ms typical; 196 ms median RTT on DI 0.4.1",
            "di_score": "60.24 (DI 0.4.1 ref)",
            "evidence": "E2/E3",
            "url": "https://docs.typesafe.ai/models"
        },
        {
            "vendor": "OpenAI",
            "model": "OpenAI Decisions API (GPT-6 Luna)",
            "status": "GA / Beta→GA (announced 2026-09-22; beta 10-06; Foundry 11-06)",
            "status_zh": "开放接入（09-22 发布；10-06 公测；11-06 登陆 Azure Foundry）",
            "input_price": "$0.10 / 1M tok",
            "output_price": "Free ($0)",
            "context": "Long context (API managed)",
            "primitives": "predicate (=noul) / choice / score",
            "modalities": "Text, JSON, Image (base64)",
            "base_open": "Closed (gpt-6-luna behind /v1/decisions)",
            "latency_note": "Sub-200 ms class",
            "di_score": "Evaluated on AA DI v2.1",
            "evidence": "E2",
            "url": "https://developers.openai.com/api/docs/guides/decisions"
        },
        {
            "vendor": "Google DeepMind",
            "model": "Gemini Decision 1 (gemini-decision-1)",
            "status": "GA in AI Studio (launched 2026-11-11)",
            "status_zh": "正式发布（2026-11-11，Google AI Studio）",
            "input_price": "$0.10 / 1M tok (free tier available)",
            "output_price": "Free ($0)",
            "context": "262K tokens (up to 1,000 Qs / call)",
            "primitives": "yes/no / choice (2–255) / score",
            "modalities": "Text, Image, Audio, Video, PDF",
            "base_open": "Closed (native multimodal Gemini)",
            "latency_note": "50–100 ms compute; 150–250 ms E2E; ~5× cheaper than Flash-Lite",
            "di_score": "Top-3 on AA Omniscience & HLE-MC",
            "evidence": "E2/E3",
            "url": "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/"
        },
        {
            "vendor": "Microsoft Foundry",
            "model": "Microsoft-Decision-1.1",
            "status": "GA (v1 preview 2026-10-09; v1.1 GA 2026-11-17)",
            "status_zh": "正式商用 GA（v1 10-09 预览；v1.1 11-17 GA）",
            "input_price": "$0.042 Global ($0.046 US / $0.05 EU & APAC)",
            "output_price": "Free ($0)",
            "context": "32K+ (custom inference engine)",
            "primitives": "noul / choice / score (/v1/systemone)",
            "modalities": "Text, JSON, up to 8 Images",
            "base_open": "Hosted on Gemma-4-26B-A4B MoE (v1 was Qwen3.5-9B)",
            "latency_note": ">2× faster than Decision-1; 4,000+ enterprise customers",
            "di_score": "68.0 on AA DI v2.1; 78.8% avg (102 benches)",
            "evidence": "E2/E3",
            "url": "https://commandline.microsoft.com/microsoft-decision-model-ga/"
        },
        {
            "vendor": "Perplexity AI",
            "model": "Perplexity Decisions (pplx-decider-v1.1 / v1.2 / v1.3)",
            "status": "GA (2026-10-05; v1.3 adds Locate spans)",
            "status_zh": "正式商用 + 开源权重（10-05 GA；v1.3 新增 Locate 片段抽取）",
            "input_price": "$0.02 / 1M tok (halved from $0.04)",
            "output_price": "Free ($0)",
            "context": "Long context + 32×32 image tiles",
            "primitives": "noul / choice / score / locate",
            "modalities": "Text, Image",
            "base_open": "Apache-2.0 open weights (Qwen3.8-27B & 4B Flash)",
            "latency_note": "139.4 ms med (27B v1.3); 94.0 ms (Flash 4B)",
            "di_score": "67.98 (v1.2) / 67.67 (v1.3) Text; 72.78 Vision",
            "evidence": "E1/E2/E3",
            "url": "https://huggingface.co/perplexity-ai/pplx-decider-v1.3"
        },
        {
            "vendor": "Liquid AI",
            "model": "Liquid d1.2 / d1.3-ultra & d1-2B",
            "status": "GA (d1 2026-09-30; vision 10-05; d1.3-ultra Nov 2026)",
            "status_zh": "正式商用 + 开源小模型（d1.3-ultra 11月发布）",
            "input_price": "$0.02 (d1.1) – $0.042 (d1.3-ultra) / 1M tok",
            "output_price": "Free ($0)",
            "context": "Multimodal shared context",
            "primitives": "noul / choice / score / extract",
            "modalities": "Text, Image, Audio (hosted); Video (d1-2B)",
            "base_open": "Hosted ultra + Open d1-2B (LFM Open License)",
            "latency_note": "191 ms/task ($133 per 1M tasks on AA DI v2.1)",
            "di_score": "#1 on AA DI v2.1 (76.4, Brier 0.148)",
            "evidence": "E2/E3",
            "url": "https://docs.liquid.ai/lfm/models/decision-models"
        },
        {
            "vendor": "Cloudflare",
            "model": "Clef / Clef-Flash / Clef-Omni",
            "status": "GA (2026-10-01) + Apache-2.0 Open Weights",
            "status_zh": "Cloudflare 托管 + Apache-2.0 开源（10-01）",
            "input_price": "Workers AI / $0 self-hosted",
            "output_price": "Free ($0)",
            "context": "Multimodal joint schema",
            "primitives": "noul / choice / score (Jev-API compatible)",
            "modalities": "Text, JSON, Image, Audio (Omni)",
            "base_open": "Apache-2.0 (Qwen3.8-27B / 3.5-9B / 3-Omni-30B-A3B)",
            "latency_note": "102.1 ms med (Clef); 53.4 ms (Flash)",
            "di_score": "54.92 (Clef) / 45.04 (Omni) on DI 0.4.1",
            "evidence": "E1/E2/E3",
            "url": "https://huggingface.co/Cloudflare/clef"
        },
        {
            "vendor": "Base Labs / Baseten",
            "model": "Mammoth 1 (27B) / Bison 31B / Elephant 1",
            "status": "GA Hosted on Baseten (zero data retention)",
            "status_zh": "Baseten 托管商用（零数据保留）",
            "input_price": "$0.04 (Elephant) – $0.10 (Mammoth) / 1M tok",
            "output_price": "Free ($0)",
            "context": "Long context",
            "primitives": "noul / choice / score (/v1/systemone)",
            "modalities": "Text, JSON",
            "base_open": "Hosted (Qwen3.5-27B / 31B class)",
            "latency_note": "114–220 ms median",
            "di_score": "68.44 (DI 0.4.1); Bison 31B best Brier 0.141 on AA",
            "evidence": "E2/E3",
            "url": "https://www.baseten.co/library/mammoth-1/"
        },
        {
            "vendor": "Fastino AI",
            "model": "GLiDE 27B (adaptive thinking & no-thinking)",
            "status": "Hosted + HF preview (v1.2.1-loop)",
            "status_zh": "托管服务 + HF 发布（v1.2.1-loop）",
            "input_price": "$0.15 / 1M tok (hosted tracker)",
            "output_price": "Free ($0)",
            "context": "Long context",
            "primitives": "noul / choice / score",
            "modalities": "Text, JSON",
            "base_open": "Qwen3.8-27B full fine-tune (looped/adaptive)",
            "latency_note": "122.4 ms med / 1545 ms p95 on DI 0.4.1",
            "di_score": "#5 Overall on DI 0.4.1 (73.37, ECE 2.09%)",
            "evidence": "E2/E3",
            "url": "https://huggingface.co/fastino/GLiDE-27B"
        },
        {
            "vendor": "OpenRouter",
            "model": "OpenRouter Decisions API (Alpha Multi-Provider)",
            "status": "Alpha (unified router across 9+ publishers)",
            "status_zh": "Alpha 统一聚合路由（接入 9+ 厂商）",
            "input_price": "Pass-through vendor pricing",
            "output_price": "Free ($0)",
            "context": "Per upstream provider",
            "primitives": "Unified state + questions schema",
            "modalities": "Per upstream provider",
            "base_open": "Multi-vendor gateway",
            "latency_note": "Upstream + gateway overhead",
            "di_score": "Gateway",
            "evidence": "E2",
            "url": "https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-request"
        },
        {
            "vendor": "Upstage",
            "model": "Solar Decide (Solar Mini 4)",
            "status": "Beta",
            "status_zh": "Beta 公测",
            "input_price": "Usage-based (Beta)",
            "output_price": "Free ($0)",
            "context": "512K tokens",
            "primitives": "noul / choice / score (Jev format)",
            "modalities": "Text, JSON",
            "base_open": "Closed (Solar Mini 4)",
            "latency_note": "Low-latency Flash variant",
            "di_score": "Pending independent DI 0.4.1",
            "evidence": "E2/U",
            "url": "https://console.upstage.ai/docs/models/solar-decide"
        },
        {
            "vendor": "Inception Labs",
            "model": "Mercury Decide",
            "status": "Hosted API + OpenRouter route",
            "status_zh": "托管 API + OpenRouter 免费路由",
            "input_price": "Free preview / API tiers",
            "output_price": "Free ($0)",
            "context": "API managed",
            "primitives": "System One decision schema",
            "modalities": "Text",
            "base_open": "Closed (diffusion-LLM lab; exact decision arch U)",
            "latency_note": "Claims up to 14 decisions/s",
            "di_score": "Pending independent DI 0.4.1",
            "evidence": "E2/U",
            "url": "https://docs.inceptionlabs.ai"
        },
        {
            "vendor": "Tazo Labs",
            "model": "Tazo Audio-Native Decision Model",
            "status": "Hosted API (voice agents)",
            "status_zh": "托管语音原生决策 API",
            "input_price": "Audio-stream billing",
            "output_price": "Free ($0)",
            "context": "Live audio stream (no ASR step)",
            "primitives": "Turn-taking / wait / respond / yield / intent",
            "modalities": "Raw Audio (acoustic-native)",
            "base_open": "Closed (weights/loss U)",
            "latency_note": "Real-time acoustic window",
            "di_score": "Domain-specific (voice)",
            "evidence": "E2/U",
            "url": "https://tazolabs.com/"
        },
        {
            "vendor": "Parallel AI",
            "model": "Parallel Decisions",
            "status": "Hosted API (web-grounded decisions)",
            "status_zh": "联网证据检索型决策 API",
            "input_price": "API tiered",
            "output_price": "Free ($0)",
            "context": "Live web evidence + citations",
            "primitives": "Typed answers + probabilities + citations",
            "modalities": "Text + live web search",
            "base_open": "Closed hosted system",
            "latency_note": "Includes live retrieval latency",
            "di_score": "Retrieval-augmented",
            "evidence": "E2",
            "url": "https://docs.parallel.ai/decisions/decisions-quickstart"
        }
    ]

    # Deep Open-Weight & Landmark Models (52 curated deep records combining local audits + Dec 2026 frontier)
    open_models = [
        {
            "name": "REAX 1.4",
            "org": "Bittensor Subnet-92 / decisionmodels",
            "date": "2026-11-29",
            "family": "F6",
            "base": "Multi-model ensemble (fine-tune + karpo-31B + d3-ultra)",
            "params": "88.63B served",
            "readout": "Ensemble probability averaging (1 GPU)",
            "training": "Miner-trained FT + multi-family ensemble",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #1: 74.78 Full | 1.86% ECE | 155 ms med",
            "evidence": "E2/E3",
            "caveat_en": "Serves 88.6B total params across 3 models; latency & VRAM reflect ensemble overhead.",
            "caveat_zh": "单卡集成三模型共 88.6B 参数，显存与部署成本显著高于单模型。",
            "url": "https://huggingface.co/decisionmodels/REAX-1.4"
        },
        {
            "name": "Duumvir Decider (31B)",
            "org": "tardellirs",
            "date": "2026-11-28",
            "family": "F6",
            "base": "google/gemma-4-31B-it",
            "params": "35.68B served",
            "readout": "Multi-pass / inference-technique readout",
            "training": "Gemma-4-31B decision adaptation",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #2: 74.31 Full | 3.94% ECE | 155.7 ms med",
            "evidence": "E2/E3",
            "caveat_en": "Within 0.47 pts of #1 (statistically tied under 0.9 pt tie band).",
            "caveat_zh": "距第一名仅差 0.47 分（处于 0.9 分并列带内）。",
            "url": "https://huggingface.co/tardellirs/duumvir-decider"
        },
        {
            "name": "karpo-decision-31B",
            "org": "MachinePulse AI",
            "date": "2026-11-12",
            "family": "F1",
            "base": "google/gemma-4-31B-it",
            "params": "31.27B",
            "readout": "Single-pass option readout",
            "training": "Full fine-tune",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #3 (Top single-model): 73.86 Full | 4.77% ECE | 94.3 ms med",
            "evidence": "E2/E3",
            "caveat_en": "Fastest sub-100ms single model above 73.5 Full; also used inside REAX 1.4 ensemble.",
            "caveat_zh": "73.5 分以上最快单模型（94.3 ms）；亦被 REAX 1.4 选为集成基座之一。",
            "url": "https://huggingface.co/MachinePulseAI/karpo-decision-31B"
        },
        {
            "name": "KnowLine 31B Gen2",
            "org": "PelaAI",
            "date": "2026-11-15",
            "family": "F5",
            "base": "google/gemma-4-31B-it",
            "params": "31.27B (family 0.8B–35B-A3B)",
            "readout": "Option readout",
            "training": "Self-evolving agent-driven training loop",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #8: 72.25 Full | 2.11% ECE | 205 ms med",
            "evidence": "E2/E3",
            "caveat_en": "Strong ECE (2.11%) with higher p95 tail latency (2260 ms).",
            "caveat_zh": "校准优异（ECE 2.11%），但 p95 尾延迟较高（2260 ms）。",
            "url": "https://huggingface.co/PelaAI/KnowLine-31B-Gen2"
        },
        {
            "name": "Strands Decider v2 31B & 2B",
            "org": "AWS Strands Labs",
            "date": "2026-11-18",
            "family": "F3",
            "base": "google/gemma-4-31B-it (v2) / Qwen3.5-2B-Base (v1)",
            "params": "31B (v2) / 2B (v1, ~1M pointer head)",
            "readout": "Pointer head (v1) / calibrated option head (v2)",
            "training": "Open dataset & scripts (Apache-2.0)",
            "modalities": "Text",
            "license": "Apache-2.0",
            "benchmark": "DI 0.4.1 #9: 72.12 Full | 2.31% ECE | 109.8 ms med",
            "evidence": "E1/E2/E3",
            "caveat_en": "v1 2B pointer-head recipe differs from v2 31B Gemma-4 architecture; do not conflate.",
            "caveat_zh": "v1 2B（Qwen Pointer 头）与 v2 31B（Gemma-4）配方不同，不可混为一谈。",
            "url": "https://github.com/strands-labs/strands-decider"
        },
        {
            "name": "Copernicus-31B / 57B",
            "org": "Poindexter Labs",
            "date": "2026-11-20",
            "family": "F1",
            "base": "google/gemma-4-31B-it / 57B",
            "params": "31B / 57B",
            "readout": "Calibrated option readout",
            "training": "Full fine-tune",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #10/#11: 72.11 (1.80% ECE) / 71.80 (1.43% ECE — best top-20 ECE)",
            "evidence": "E2/E3",
            "caveat_en": "Copernicus-57B achieves the lowest ECE (1.43%) among top-20 DI 0.4.1 models.",
            "caveat_zh": "Copernicus-57B 以 1.43% 取得 DI 0.4.1 前 20 名最低 ECE。",
            "url": "https://huggingface.co/spaces/multimodalart/jev-decision-index"
        },
        {
            "name": "Sieve 31B v4 (0.8B–31B)",
            "org": "Sthānika AI",
            "date": "2026-11-27",
            "family": "F4",
            "base": "google/gemma-4-31B-it",
            "params": "31.27B (family 0.8B–31B)",
            "readout": "Option-letter logits + bidirectional global attention",
            "training": "Full fine-tune with hybrid Brier/CE loss & fixed training temp",
            "modalities": "Text, Vision (v3: 72.07 Vision DI)",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #14: 71.52 Full | 5.92% ECE | 223.9 ms med",
            "evidence": "E1/E2/E3",
            "caveat_en": "Fixed training temperature is a method choice, not a domain-shift calibration guarantee.",
            "caveat_zh": "固定训练温度是训练策略，不自动保证跨域后的概率校准。",
            "url": "https://huggingface.co/sthanika-ai/Sieve-31B-v4"
        },
        {
            "name": "vLLM-SR Decision 3.0 (d3 / d3-turbo / d3-ultra / flash / mini / nano / lite / edge)",
            "org": "vLLM Semantic Router",
            "date": "2026-10-10 (d3) / 11-15 (d3-ultra)",
            "family": "F3",
            "base": "Qwen/Qwen3.8-27B (d3/turbo/ultra) & Qwen3.5 9B–0.8B",
            "params": "0.595B (edge) to 26.09B (d3/ultra); 1.31M FP32 readout",
            "readout": "255-slot FP32 code head + partial non-causal full-attention (48 causal DeltaNet + 16 non-causal full)",
            "training": "Full-weight release; exact training dataset/loss undisclosed in inference package",
            "modalities": "Text, Image (1.64M px), Video (2 FPS, 4–32 frames)",
            "license": "Apache-2.0",
            "benchmark": "DI 0.4.1 #21 d3-ultra: 70.18 Full | Vision DI #12 d3-turbo v1.1: 72.46 | NVFP4/FP8/AWQ",
            "evidence": "E1/E2/E3",
            "caveat_en": "Verified locally (E1): per-question independent sequences (batched, not shared-state prefix tree). d3-edge prunes 24→12 layers (L,L,F,L,L,F,L,L,F,F,F,F).",
            "caveat_zh": "本地源码实证（E1）：每个问题构造独立序列按批前向，非共享状态前缀树；d3-edge 实际裁剪为 12 层非均匀混合布局。",
            "url": "https://huggingface.co/collections/vllm-sr/decision-30"
        },
        {
            "name": "Bespoke Nimble v4.1 Max (27B & 9B)",
            "org": "Bespoke Labs",
            "date": "2026-11-14",
            "family": "F5",
            "base": "Qwen/Qwen3.8-27B (v4.1) / Qwen3.5-9B (v1)",
            "params": "27B / 9B",
            "readout": "Option readout",
            "training": "Contrastive counterfactual data curation + CE (not InfoNCE)",
            "modalities": "Text",
            "license": "Apache-2.0",
            "benchmark": "DI 0.4.1 #23: 70.03 Full | 7.44% ECE | 107.1 ms med",
            "evidence": "E1/E2/E3",
            "caveat_en": "Key methodological innovation is minimal-fact-flip contrastive data curation with family-grouped splits.",
            "caveat_zh": "核心方法创新在于最小事实翻转的反事实数据构造与家族级切分，而非对比损失函数。",
            "url": "https://github.com/bespokelabsai/nimble"
        },
        {
            "name": "H2O Lightning 31B v1.3.0 / Bolt 74B / E4B",
            "org": "H2O.ai",
            "date": "2026-11-22",
            "family": "F1",
            "base": "Gemma-4-31B-it / Nemotron-3.5-Bolt-74B-A9B / Gemma-4-E4B",
            "params": "31B / 74B-A9B / E4B",
            "readout": "Calibrated multimodal option readout",
            "training": "Full fine-tune",
            "modalities": "Text, Vision",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #24: 69.92 (4.05% ECE) | Vision DI #10: 72.87 | E4B: 24.1 ms med",
            "evidence": "E2/E3",
            "caveat_en": "E4B variant delivers 47.99 Full at 24.1 ms median latency and 2.98% ECE.",
            "caveat_zh": "E4B 轻量版在 24.1 ms 中位延迟下实现 47.99 分与 2.98% ECE。",
            "url": "https://huggingface.co/spaces/multimodalart/jev-decision-index"
        },
        {
            "name": "Decider-31B (NVFP4)",
            "org": "Mapika",
            "date": "2026-10-08",
            "family": "F7",
            "base": "google/gemma-4-31B-it",
            "params": "31B (NVFP4 quantized)",
            "readout": "Label-token readout + per-K temperature + adaptive reverse 2nd reading",
            "training": "Merged FT on public train splits + synthetic decisions",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.4.1 #57: 66.03 Full | 2.43% ECE | 72.3 ms med (DI 0.3.2 was #3)",
            "evidence": "E1/E2/E3",
            "caveat_en": "Not strictly single-pass: uncertain items trigger reverse-order second reading merged in log-prob space.",
            "caveat_zh": "非严格单次前向：低置信样本会触发反序第二次阅读并在对数概率空间融合。",
            "url": "https://github.com/Mapika/decider"
        },
        {
            "name": "Linne Oak 1.0 (31B)",
            "org": "Linne",
            "date": "2026-10-14",
            "family": "F4",
            "base": "google/gemma-4-31B-it",
            "params": "31B",
            "readout": "Bidirectional full-attention + LM row logits (retains logit softcap)",
            "training": "English + Vietnamese decision-format FT (dataset undisclosed)",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "DI 0.3.2 #2: 65.61 Full | 10.55% ECE | 105.3 ms med",
            "evidence": "E1/E2/E3",
            "caveat_en": "High score paired with 10.55% ECE; local engine exposes Choice/Noul subset.",
            "caveat_zh": "得分高但 ECE 达 10.55%；本地引擎主要覆盖 Choice/Noul。",
            "url": "https://huggingface.co/spaces/multimodalart/jev-decision-index"
        },
        {
            "name": "Jeva-4B (System One from First Principles)",
            "org": "National University of Singapore (Qi Li, Xinchao Wang)",
            "date": "2026-10-18 (arXiv v2)",
            "family": "F3",
            "base": "Qwen/Qwen3.5-4B (24 linear + 8 full attn)",
            "params": "4B backbone + 13.37M core (2×2560→768 proj + 1-layer 8-head SwiGLU stack) + r64 LoRA",
            "readout": "Independent option encoding + state-only cross-attn mixer + explicit null coverage gate",
            "training": "Multi-stage curriculum + factorized conditional/joint CE (supervised, NOT RLCD)",
            "modalities": "Text, JSON",
            "license": "Apache-2.0",
            "benchmark": "Exact permutation symmetry; 27.98× warm cache speedup; explicit open-set null AUROC",
            "evidence": "E1/E2",
            "caveat_en": "Verified locally (E1): 13,370,117 core params counted in CPU check. Public simplified trainer differs from paper's full curriculum/aux losses.",
            "caveat_zh": "本地 CPU 验证（E1）：核心新增 13,370,117 参数；公开简化训练脚本与论文多阶段辅助损失配方存在差异。",
            "url": "https://github.com/LiQiiiii/Jeva"
        },
        {
            "name": "UniJev (2B & 9B Trimodal + CORA)",
            "org": "arXiv:2610.25784",
            "date": "2026-10-20",
            "family": "F5",
            "base": "Multimodal 2B & 9B backbones",
            "params": "2B / 9B",
            "readout": "Shared trimodal candidate scoring head",
            "training": "Joint SFT for accuracy → CORA (Confidence-Outcome Reliability Alignment) for calibration",
            "modalities": "Text, Image, Video",
            "license": "Research paper",
            "benchmark": "Benchmarked 5 RLCD algorithms: CtR cut image ECE 0.060→0.025 while 4 RLCD variants worsened ECE; CORA improves visual calibration without RL",
            "evidence": "E2",
            "caveat_en": "Demonstrates separating accuracy (SFT) from calibration (CORA) outperforms unstable RL on multimodal inputs.",
            "caveat_zh": "实证分离准确率（SFT）与校准（CORA）在图文视频模态上优于不稳定的 RL 阶段。",
            "url": "https://arxiv.org/abs/2610.25784"
        },
        {
            "name": "OpenJev-RLCD",
            "org": "Zhimin Gao & Pichao Wang (arXiv:2609.38850)",
            "date": "2026-09-30",
            "family": "F5",
            "base": "Qwen/Qwen3-1.7B",
            "params": "1.7B",
            "readout": "Post-rationale Answer: token softmax readout",
            "training": "Stage 1 pathwise Brier calibration → Stage 2 REINFORCE (sf=0.3, LOO baseline, KL β=0.04)",
            "modalities": "Text",
            "license": "MIT",
            "benchmark": "GSM8K-Verify 92.2% / 0.135 Brier / 81% Cov@5% vs GRPO 19%; MMLU-Pro 47.7% / 28% Cov@20% vs GRPO 0%",
            "evidence": "E1/E2",
            "caveat_en": "Verified locally (E1): STILL generates text rationales at inference — NOT a zero-decode Jev clone. Publishes key negative results (mixture objective rewards disagreement; no-KL switches reasoning off).",
            "caveat_zh": "本地源码实证（E1）：推理时仍生成文字推理链，并非无解码版 Jev；公开了混合目标奖励分歧、无 KL 关闭推理等重要负向结果。",
            "url": "https://github.com/ZimmyGao/openjev-rlcd"
        },
        {
            "name": "Kev 1.0 (0.8B / 4B / 9B / 27B)",
            "org": "Jared Palmer",
            "date": "2026-10-12",
            "family": "F3",
            "base": "Qwen3.5-0.8B/4B/9B-Base & Qwen3.8-27B post-trained",
            "params": "0.8B / 4B / 9B (adapter) / 27B (full weights, 2.62M pointer head)",
            "readout": "Shared-prefix state + isolated question branches + pointer head + fitted temperature",
            "training": "CE/SFT (0.8B–9B frozen base+adapter; 27B full FT + 85/15 merge + held-out temp scaling)",
            "modalities": "Text (validated up to 65K tokens on 27B)",
            "license": "Apache-2.0",
            "benchmark": "DI 0.4.1: 59.56 Full (27B, 2.18% ECE, 135 ms); Breadth-v1 52.3 vs Jev 54.0; CUDA + Apple MLX",
            "evidence": "E1/E2/E3",
            "caveat_en": "Verified locally (E1): Drop-in /v1/systemone for TypeSafe SDK; small adapter recipe does not apply to 27B full-weight v2.",
            "caveat_zh": "本地源码实证（E1）：完全兼容 TypeSafe SDK；注意 0.8B–9B 冻结底座适配器配方与 27B 全参微调版本不同。",
            "url": "https://github.com/jaredpalmer/kev"
        },
        {
            "name": "Laya (421M / 322M Multilingual / Typed)",
            "org": "Convai Innovations (Nandha Kishor M)",
            "date": "2026-09-18 (v0.4.6 Oct 2026)",
            "family": "F2",
            "base": "ModernBERT-large (421M) & mmBERT-base (322M, 100+ langs)",
            "params": "421M / 322M",
            "readout": "Question-type embedding + 2-layer decision Transformer + marker scorer + router",
            "training": "Gaussian policy gradient + soft CE + temperature calibration (checkpoint router)",
            "modalities": "Text (100+ languages, up to 8,192 tokens on multilingual)",
            "license": "Apache-2.0",
            "benchmark": "DI 0.4.1: 9.21 Full @ 5.8 ms med; fine-tuned typed-decisions 76.6% vs 36.2% zero-shot; ONNX/CoreML/MLX/laya.cpp",
            "evidence": "E1/E2/E3",
            "caveat_en": "Verified locally (E1): Checkpoint router ≠ neural MoE. External audit (arXiv:2612.00235) found 28% order consistency across 11 orders and miscalibrated shipped temps.",
            "caveat_zh": "本地源码实证（E1）：多权重路由并非神经 MoE；外部审计（arXiv:2612.00235）发现跨 11 种选项顺序仅 28% 一致且默认温度恶化校准。",
            "url": "https://github.com/NandhaKishorM/laya"
        },
        {
            "name": "IBM Granite Switch 4.1-8B",
            "org": "IBM Granite",
            "date": "2026-10-28",
            "family": "F8",
            "base": "Granite 4.1 8B",
            "params": "8B + hot-swap decision aLoRA",
            "readout": "Activated LoRA (aLoRA) decision adapter sharing one KV cache",
            "training": "Multi-adapter (chat + guardian + speech + decision)",
            "modalities": "Text, Speech",
            "license": "Apache-2.0",
            "benchmark": "4.8K+ HF downloads; hot-swaps decision head without recomputing chat KV cache",
            "evidence": "E2",
            "caveat_en": "Pioneers shared-KV adapter switching between generative chat and System-1 decision gating in one endpoint.",
            "caveat_zh": "率先在同一服务实例内通过共享 KV 缓存实现对话生成与 System-1 决策 aLoRA 的热切换。",
            "url": "https://huggingface.co/ibm-granite/granite-switch-4.1-8b"
        },
        {
            "name": "inkling-2-mini-decision ('System 1.5')",
            "org": "eltokh7",
            "date": "2026-11-25",
            "family": "F7",
            "base": "Inkling-2-Mini (Looped Transformer)",
            "params": "Compact looped backbone",
            "readout": "Looped-transformer adaptive depth + conformal risk control + System-2 escalation head",
            "training": "Adaptive recurrent depth + calibrated escalation",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "Bridges Loop Transformers & Decision Models via conformal risk gating",
            "evidence": "E2",
            "caveat_en": "Notable convergence point between recurrent-depth looped transformers and probabilistic decision models.",
            "caveat_zh": "循环 Transformer 自适应深度与概率决策模型共形风险控制的代表性交叉成果。",
            "url": "https://huggingface.co/eltokh7/inkling-2-mini-decision"
        },
        {
            "name": "Qwen-Audio-3.1-Jev & Optio-Audio-Jev",
            "org": "FunAudioLLM / arXiv:2612.04027",
            "date": "2026-12-01",
            "family": "F3",
            "base": "Qwen3.5-35B-A3B (audio) + Streaming Tiny",
            "params": "35B-A3B MoE + Tiny",
            "readout": "Choice/Noul/Score heads; Optio-Audio-Jev uses option-count-free 1-token-per-option readout",
            "training": "Audio decision post-training",
            "modalities": "Audio, Streaming Audio",
            "license": "CC BY-NC-SA",
            "benchmark": "Optio-Audio-Jev holds accuracy at 50+ options where Jev-style fixed heads collapse",
            "evidence": "E2",
            "caveat_en": "Non-commercial license (CC BY-NC-SA) on Qwen-Audio-3.1-Jev weights.",
            "caveat_zh": "Qwen-Audio-3.1-Jev 权重采用 CC BY-NC-SA 非商用许可。",
            "url": "https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev"
        },
        {
            "name": "Jeveration (Single-Pass Image Gen as Decision)",
            "org": "linlinlinlinsdada",
            "date": "2026-11-19",
            "family": "F8",
            "base": "Frozen Qwen3.5-4B + TiTok",
            "params": "4B + visual tokenizer",
            "readout": "Whole 512×512 image returned as ONE joint decision in a single forward pass",
            "training": "Joint visual-token decision framing",
            "modalities": "Text↔Image (T2I, edge/depth→img, segmentation, normals)",
            "license": "Open weights (HF)",
            "benchmark": "78 ms per 512×512 image — 122× faster than unified AR models, one checkpoint",
            "evidence": "E2",
            "caveat_en": "Radical expansion of the non-autoregressive decision paradigm into visual synthesis.",
            "caveat_zh": "将非自回归单次前向决策范式大胆拓展至 512×512 图像生成与多视觉任务。",
            "url": "https://huggingface.co/linlinlinlinsdada/Jeveration"
        },
        {
            "name": "OTel-2.0-Decision-26B-A4B",
            "org": "Open Telco AI (GSMA/AT&T/Microsoft/Dell/AMD/Red Hat)",
            "date": "2026-11-09",
            "family": "F8",
            "base": "google/gemma-4-26B-A4B (W4A16 + GGUF)",
            "params": "26B-A4B MoE (4-bit)",
            "readout": "/v1/systemone on vLLM nightly & llama.cpp",
            "training": "Telecom vertical specialization",
            "modalities": "Text",
            "license": "Open weights (HF)",
            "benchmark": "JevBench public 86.6–87.5%; ~1.8M–2.5M HF downloads (highest-downloaded vertical decision model)",
            "evidence": "E2",
            "caveat_en": "Vertical telecom specialist with AMD MI350P / Strix Halo / H100 recipes.",
            "caveat_zh": "电信垂直领域标杆模型，下载量超 180 万次，配套 AMD 与 NVIDIA 推理配方。",
            "url": "https://huggingface.co/farbodtavakkoli/OTel-2.0-Decision-26B-A4B-4bit"
        },
        {
            "name": "AgentDoG-Jev (0.8B–8B)",
            "org": "Shanghai AI Lab (AI45Research)",
            "date": "2026-12-01",
            "family": "F8",
            "base": "Qwen3.5 (0.8B–8B)",
            "params": "0.8B / 4B / 8B",
            "readout": "Single-pass agent trajectory safety guard",
            "training": "Agent safety trajectory scoring",
            "modalities": "Text / Agent traces",
            "license": "Open weights (HF)",
            "benchmark": "Judges full multi-step agent trajectories in one forward pass",
            "evidence": "E2",
            "caveat_en": "Designed as advisory/gating trajectory safety screen, not a replacement for OS sandboxes.",
            "caveat_zh": "面向智能体全轨迹的单次前向安全护栏，仍须与确定性沙箱配合。",
            "url": "https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B"
        },
        {
            "name": "Piccolo 27B VL / WeMM-Decision / Valen-1.5 27B",
            "org": "Vision DI 0.4 Leaders (Piccolo / WeMM / Valen-Team)",
            "date": "2026-11-24",
            "family": "F4",
            "base": "27B Multimodal VL backbones",
            "params": "27B VL",
            "readout": "Multimodal option readout",
            "training": "Multimodal decision post-training (text+image+video)",
            "modalities": "Text, Image, Video",
            "license": "Open weights (HF / Apache-2.0 for Valen)",
            "benchmark": "Vision DI 0.4: #1 Piccolo 76.77, #3 WeMM 75.99, #8 Valen-1.5 73.29",
            "evidence": "E2/E3",
            "caveat_en": "Vision calibration remains fragile (arXiv:2611.30096 shows under-additivity; 2611.28535 shows 41% suffix flips).",
            "caveat_zh": "视觉决策校准仍脆弱（arXiv:2611.30096 指出普遍欠可加性；2611.28535 指出图像置后导致 41% 翻转）。",
            "url": "https://github.com/Valen-Team/Valen"
        },
        {
            "name": "Jeeves (9B CISPO + Diffusion Drafter)",
            "org": "PostHog",
            "date": "2026-10-08",
            "family": "F7",
            "base": "Qwen3.5-9B",
            "params": "9B + LoRA + pointer head",
            "readout": "Pointer head after diffusion-drafted reasoning",
            "training": "SFT → CISPO RL to reason before deciding",
            "modalities": "Text",
            "license": "Apache-2.0",
            "benchmark": "0.935 vs 0.866 Jev on JevBench 231 public items",
            "evidence": "E2",
            "caveat_en": "Uses actual reasoning + diffusion drafter rather than pure zero-token prefill.",
            "caveat_zh": "包含真实推理与扩散草稿解码，而非纯粹零 token prefill。",
            "url": "https://github.com/PostHog/jeeves"
        },
        {
            "name": "WebJev (35B-A3B Browser Agent Decision)",
            "org": "lexmount",
            "date": "2026-10-09",
            "family": "F8",
            "base": "Qwen3.5-35B-A3B-Base (MoE)",
            "params": "34.7B total / 3B active",
            "readout": "Selects next browser operation & DOM target element",
            "training": "Public + live-web trajectories",
            "modalities": "Text / DOM / Browser state",
            "license": "Apache-2.0",
            "benchmark": "38.5% vs 16.7% Jev 1.13 on 125 deterministic browser tasks",
            "evidence": "E2",
            "caveat_en": "Text input still generated by a helper LLM; task score measures model + harness jointly.",
            "caveat_zh": "表单文本输入仍由辅助 LLM 生成；任务完成率反映模型与 harness 的联合表现。",
            "url": "https://github.com/lexmount/WebJev"
        },
        {
            "name": "VideoJev (4B & 35B-A3B)",
            "org": "MCG-NJU",
            "date": "2026-11-05",
            "family": "F8",
            "base": "Qwen3.5 4B & 35B-A3B",
            "params": "4B / 35B-A3B",
            "readout": "Scores temporal candidates and answer options for video grounding",
            "training": "Video temporal decision tuning",
            "modalities": "Video, Text",
            "license": "Open weights (GitHub)",
            "benchmark": "Zero-decode temporal grounding & video QA",
            "evidence": "E2",
            "caveat_en": "Frame sampling density remains the physical bottleneck for fast temporal actions.",
            "caveat_zh": "帧采样密度仍是捕捉瞬时动作的物理上限。",
            "url": "https://github.com/MCG-NJU/VideoJev"
        },
        {
            "name": "Regional & Multilingual Wave (Bielik One / FRIDA / T-Decision-1 / OpenThai / Phocinae-Largha)",
            "org": "SpeakLeash / SberAI / T-Tech / iApp / Phocinae",
            "date": "2026-11-12 – 12-01",
            "family": "F2",
            "base": "Gemma/Qwen/mmBERT/Sber V2 MoE (150M–28B)",
            "params": "144M – 28B-A2.5B",
            "readout": "Typed Choice/Score/Noul across PL/EU, RU/EN, TH/EN, ZH/EN",
            "training": "Regional corpora + multilingual adaptation",
            "modalities": "Text (FRIDA V2 adds Multimodal)",
            "license": "Mostly Apache-2.0 / Open",
            "benchmark": "Addresses cross-lingual calibration collapse shown in arXiv:2611.33307",
            "evidence": "E2",
            "caveat_en": "Machine-translated eval splits can overstate native-language calibration.",
            "caveat_zh": "机器翻译测试集可能高估母语语境下的真实校准质量。",
            "url": "https://huggingface.co/speakleash/Bielik-One-11B-v3.1-r1"
        },
        {
            "name": "Bobcat 1.3 (31B) / Darwin-27B-ZTC / MORJ 1.0.1 / AnyJev L0",
            "org": "Community / Nokia Applied Research",
            "date": "2026-10-14",
            "family": "F6",
            "base": "Gemma-4-31B-it / Qwen3.8-27B",
            "params": "27B–31B",
            "readout": "Task-temp / RSI-ZTC / Multi-reading rating / Log-prob rotation + prior debias",
            "training": "SFT / RSI / Training-free (AnyJev L0)",
            "modalities": "Text",
            "license": "Open weights / code",
            "benchmark": "DI 0.3.2 #5–#9; DI 0.4.1 Bobcat 64.85 (63.8 ms med — ultra-fast 31B), Darwin 64.18",
            "evidence": "E1/E2/E3",
            "caveat_en": "AnyJev L0 proves training-free readout reaches >60 Full, but 24.03% ECE proves debiasing ≠ calibration.",
            "caveat_zh": "AnyJev L0 证明免训练即可突破 60 分，但 24.03% 的 ECE 警示无标签去偏不等于真实校准。",
            "url": "https://github.com/nokia-applied-research/AnyJev"
        },
        {
            "name": "GLiNER2.5-Decide / Jeff (jeffhub) / Intern-Decision / Standard One / RSI-Jev",
            "org": "Fastino / firelex / InternLM / StandardThinking / Shanghua-Gao",
            "date": "2026-10 – 11",
            "family": "F2",
            "base": "DeBERTa-v3 / 0.8B per-task LoRA / Qwen3.5 / Ministral-3 / Qwen3.8",
            "params": "0.4B – 27B",
            "readout": "Dynamic encoder / narrow LoRA library / masked answer skeleton / detached early-exit",
            "training": "Task-conditioned CE / Narrow LoRA / Full-vocab skeleton CE / Automated RSI loop",
            "modalities": "Text, Image (Intern-Decision, Standard One, RSI-Jev VL)",
            "license": "Apache-2.0 / MIT",
            "benchmark": "Covers specialized architectural patterns across edge, narrow enterprise, and RSI loops",
            "evidence": "E1/E2",
            "caveat_en": "Jeff (1.6K★) shows one 0.8B base + narrow LoRA per question beats giant generalists on domain tasks.",
            "caveat_zh": "Jeff（1.6K★）展示“0.8B 共享底座 + 每窄问题独立 LoRA”在垂直业务中极具性价比。",
            "url": "https://github.com/firelex/jeff"
        }
    ]

    # Inference-Only Techniques (all 10+ verified)
    inference_techniques = [
        {"name": "SemIf (formerly OpenJev)", "family": "F1", "mechanism": "Frozen LLM option-token logits + shared state + out-of-fold temperature", "cost_caveat": "T is workload-specific, not universal", "url": "https://github.com/TheoLeeCJ/SemIf-OpenJev"},
        {"name": "LitJev", "family": "F1", "mechanism": "Teacher-forced multi-token candidate text likelihood (optional coded mode)", "cost_caveat": "Length & wording sensitivity across candidates", "url": "https://github.com/zhengxuyu/litjev"},
        {"name": "TetraJev", "family": "F6", "mechanism": "2 frozen readers × 2 readouts (letter + pairwise yes/no) = 4-view R4/R2 fusion + abstention", "cost_caveat": "4× compute; shared base biases violate independence", "url": "https://github.com/FeiLiuEM/tetrajev"},
        {"name": "AnyJev L0 & Tacit", "family": "F6/F7", "mechanism": "L0: cyclic rotations fused in log-prob space + label-free prior debias; Tacit: self-distilled adaptive thinking", "cost_caveat": "L0 has 24.03% ECE — prior debiasing ≠ supervised calibration", "url": "https://github.com/nokia-applied-research/AnyJev"},
        {"name": "Tree-Attention Order Invariance", "family": "F4", "mechanism": "Parallel branch tree attention over options removes causal order dependence training-free", "cost_caveat": "≤1.1 pt accuracy delta across permutations without retraining", "url": "https://arxiv.org/abs/2611.31174"},
        {"name": "P(Yes) Test-Time Search", "family": "F7", "mechanism": "Training-free search proposing complete answers and optimizing decision model P(Yes)", "cost_caveat": "Lifts Qwen3.8-27B from 2→30/128 exact puzzles at higher test-time compute", "url": "https://arxiv.org/abs/2610.25474"},
        {"name": "jevmlx", "family": "F1/F4", "mechanism": "Compiles schema/codebook to slots & shared KV prefix on Apple Silicon MLX", "cost_caveat": "Multi-token options need trie extra rows; distinguish multi-label vs simplex", "url": "https://github.com/bnsd55/jevmlx"},
        {"name": "JEVfire", "family": "F1", "mechanism": "CUDA/vLLM batched readout + browser small-Qwen WebGPU path", "cost_caveat": "71 ms browser figure excludes environment physics", "url": "https://github.com/kikoncuo/jevfire"},
        {"name": "PocketJev", "family": "F1", "mechanism": "iPhone MLX Swift Qwen3-VL-2B 4-bit visual label logits", "cost_caveat": "Re-encodes image per call on iOS (Mac KV cache not yet ported)", "url": "https://github.com/NullPo-jp/PocketJev"},
        {"name": "reflex", "family": "F1/F4", "mechanism": "Frozen Qwen3.5-4B shared state + dual-order branches in one pass", "cost_caveat": "Important control showing naïve FT can degrade OOD/long-context accuracy", "url": "https://github.com/kshetrajna12/reflex"},
        {"name": "simple-jev", "family": "F1", "mechanism": "Frozen LLM architecture-matched prompts; maps 9-level rating to Noul [0.01, 0.99]", "cost_caveat": "Same JSON schema, different probability semantics for Noul", "url": "https://github.com/featherless-ai/simple-jev"},
        {"name": "SGLang /v1/decisions", "family": "F1", "mechanism": "Native zero-training next-token option probability endpoint for any served chat LLM", "cost_caveat": "Production serving baseline for fair controlled comparison", "url": "https://docs.sglang.io/docs/supported-models/decision_models"}
    ]

    # 36 Verified Papers (Foundations -> Sep 2026 -> Oct-Dec 2026 Frontier!)
    papers = [
        # Foundations
        {"id": "P01", "date": "1950-01", "category": "Foundations", "cat_zh": "理论奠基", "title": "Verification of Forecasts Expressed in Terms of Probability (Brier Score)", "authors": "Glenn W. Brier", "arxiv": "Monthly Weather Review 78(1)", "finding_en": "Introduces the strictly proper quadratic scoring rule minimizing expected error uniquely at the true probability distribution.", "finding_zh": "提出严格适当评分规则 Brier Score，使真实条件概率成为期望误差的唯一极小值点。", "url": "https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2"},
        {"id": "P02", "date": "1992-05", "category": "Foundations", "cat_zh": "理论奠基", "title": "Simple Statistical Gradient-Following Algorithms for Connectionist RL (REINFORCE)", "authors": "Ronald J. Williams", "arxiv": "Machine Learning 8(3)", "finding_en": "Score-function policy gradient estimator underlying rationale reinforcement in Stage 2 of OpenJev-RLCD.", "finding_zh": "提出策略梯度估计器 REINFORCE，构成 OpenJev-RLCD 第二阶段推理链强化的数学基础。", "url": "https://doi.org/10.1007/BF00992696"},
        {"id": "P03", "date": "2017-06", "category": "Foundations", "cat_zh": "理论奠基", "title": "On Calibration of Modern Neural Networks (Temperature Scaling & ECE)", "authors": "Chuan Guo et al.", "arxiv": "arXiv:1706.04599", "finding_en": "Shows modern deep nets are severely overconfident; introduces ECE and single-scalar post-hoc temperature scaling.", "finding_zh": "揭示深度神经网络普遍过度自信，奠定 ECE 指标与后置温度缩放基线。", "url": "https://arxiv.org/abs/1706.04599"},
        {"id": "P04", "date": "2022-03", "category": "Foundations", "cat_zh": "理论奠基", "title": "STaR: Bootstrapping Reasoning With Reasoning", "authors": "Eric Zelikman et al.", "arxiv": "arXiv:2203.14465", "finding_en": "Iterative self-taught rationale bootstrapping; direct baseline compared against RLCD.", "finding_zh": "用自生成正确推理链迭代微调，是 RLCD 对比的核心基线方法。", "url": "https://arxiv.org/abs/2203.14465"},
        {"id": "P05", "date": "2024-02", "category": "Foundations", "cat_zh": "理论奠基", "title": "DeepSeekMath / GRPO: Pushing the Limits of Mathematical Reasoning", "authors": "Zhihong Shao et al.", "arxiv": "arXiv:2402.03300", "finding_en": "Group Relative Policy Optimization (RLVR) — boosts accuracy but does not optimize full distributional honesty.", "finding_zh": "提出 GRPO（RLVR），显著提升推理准确率，但以正确性二元奖励为主，未直接优化完整概率校准。", "url": "https://arxiv.org/abs/2402.03300"},
        # September 2026 Launch Wave
        {"id": "P06", "date": "2026-09-15", "category": "Launch & Architecture", "cat_zh": "发布与架构", "title": "Introducing System One Models and Jev (TypeSafe AI Launch Post)", "authors": "Diogo Almeida, Erik Gafni, Sasha Sheng (TypeSafe AI)", "arxiv": "Official Blog", "finding_en": "Defines the commercial System One paradigm (Choice, Score, Noul, zero text generation, RLCD narrative, $0.042/M input).", "finding_zh": "正式开启商用 System One 决策模型范式（Choice/Score/Noul、零文本生成、RLCD 叙事、$0.042/M 输入定价）。", "url": "https://typesafe.ai/blog/introducing-system-one-models-and-jev"},
        {"id": "P07", "date": "2026-09-17", "category": "Launch & Architecture", "cat_zh": "发布与架构", "title": "Jev's Architecture Unmasked (Black-Box Empirical Probing)", "authors": "Archer Hume", "arxiv": "Technical Post", "finding_en": "Black-box timing/isolation probes hypothesizing shared-prefix parallel question branches; inspired Kev and early open clones (Evidence: H).", "finding_zh": "通过黑盒时延与隔离实验提出共享前缀并行分支假说，直接启发 Kev 等开源实现（证据等级 H）。", "url": "https://archerhume.com/posts/jevs-architecture-unmasked"},
        {"id": "P08", "date": "2026-09-24", "category": "Safety & Alignment", "cat_zh": "安全与对齐", "title": "Just Ask Jev: External Alignment Failure Detection (RLCDAlignBench)", "authors": "External Evaluation Authors", "arxiv": "arXiv:2609.29429", "finding_en": "Evaluates Jev as an external alignment-failure detector (RLCDAlignBench is an evaluation suite, NOT Jev's training recipe).", "finding_zh": "评估 Jev 检测对齐失败的能力；明确区分 RLCDAlignBench 是外部评测而非训练算法。", "url": "https://arxiv.org/abs/2609.29429"},
        {"id": "P09", "date": "2026-09-25", "category": "Safety & Calibration", "cat_zh": "安全与校准", "title": "Type-Safe Is Not Error-Free", "authors": "arXiv:2609.26758", "arxiv": "arXiv:2609.26758", "finding_en": "Models follow option names rather than definitions: yes/no naming raises decision flips up to 70.4 pp over 0/1 controls at 0% schema error.", "finding_zh": "模型更依赖选项名称而非定义：yes/no 命名相比 0/1 对照使决策翻转最高暴增 70.4 个百分点，同时保持 0% 格式错误。", "url": "https://arxiv.org/abs/2609.26758"},
        {"id": "P10", "date": "2026-09-26", "category": "Benchmarks & Audits", "cat_zh": "基准与审计", "title": "Jev in the Wild: Data-Driven Analysis of 2,170 Public GitHub Projects", "authors": "arXiv:2609.30216", "arxiv": "arXiv:2609.30216", "finding_en": "Maps the explosive first-week application ecosystem across 2,170 public repositories.", "finding_zh": "首次对 2,170 个公开 GitHub 项目做数据驱动生态测绘，揭示真实应用场景分布。", "url": "https://arxiv.org/abs/2609.30216"},
        {"id": "P11", "date": "2026-09-27", "category": "Safety & Adversarial", "cat_zh": "安全与对抗", "title": "JevAdvBench: Adversarial Benchmark for Decision Models", "authors": "arXiv:2609.31142", "arxiv": "arXiv:2609.31142", "finding_en": "812 typed questions & 9,744 single-edit attacks; untrusted opinions inside state flip decisions even with strict schema safety.", "finding_zh": "812 道类型化问题与 9,744 次单编辑攻击，表明 state 中混入不可信意见极易翻转决策。", "url": "https://arxiv.org/abs/2609.31142"},
        {"id": "P12", "date": "2026-09-28", "category": "Benchmarks & Audits", "cat_zh": "基准与审计", "title": "Typed Decision Models: An Early Evidence Audit and Evaluation Checklist", "authors": "arXiv:2609.32160", "arxiv": "arXiv:2609.32160", "finding_en": "Reviews 28 early papers; finds typed readout alone shows no universal accuracy edge over matched label-probability baselines.", "finding_zh": "系统审计首批 28 篇论文，指出同等基座与预算下，类型化读出本身并无普适准确率优势。", "url": "https://arxiv.org/abs/2609.32160"},
        {"id": "P13", "date": "2026-09-28", "category": "Calibration & Coherence", "cat_zh": "校准与一致性", "title": "Beyond Calibration: Do a Typed-Decision Model's Probabilities Obey Probability Axioms?", "authors": "arXiv:2609.33209", "arxiv": "arXiv:2609.33209", "finding_en": "Label-free coherence checks show P(X) + P(not X) deviates from 1 by 0.064 on average; simplex normalization ≠ cross-question logic coherence.", "finding_zh": "无标签公理检查发现 P(X)+P(¬X) 平均偏离 1 达 0.064，单题和为 1 不保证跨题逻辑一致。", "url": "https://arxiv.org/abs/2609.33209"},
        {"id": "P14", "date": "2026-09-28", "category": "Safety & Security", "cat_zh": "安全与防护", "title": "Evaluating System One Models for Agent Security Decisions", "authors": "arXiv:2609.33401", "arxiv": "arXiv:2609.33401", "finding_en": "Compares Jev, Laya, Decider, Nimble vs LLM judges on prompt injection; pooled ECE hides severe subgroup confident failures.", "finding_zh": "对比多款决策模型与安全分类器，揭示聚合 ECE 会掩盖关键子群的高置信误放。", "url": "https://arxiv.org/abs/2609.33401"},
        {"id": "P15", "date": "2026-09-29", "category": "Benchmarks & Audits", "cat_zh": "基准与审计", "title": "Evaluating and Benchmarking the System One Model Jev (37 Datasets / 346K Requests)", "authors": "arXiv:2609.37647", "arxiv": "arXiv:2609.37647", "finding_en": "Large-scale zero-shot run of Jev 1.13 (346,009 requests for <$10) vs Qwen3.8-27B & Gemma-4-E4B; binary vs Choice calibration diverge.", "finding_zh": "在 37 个数据集 34.6 万次请求（成本不到 10 美元）上评测 Jev 1.13，发现二元阈值与多选校准行为显著分化。", "url": "https://arxiv.org/abs/2609.37647"},
        {"id": "P16", "date": "2026-09-30", "category": "Training & RLCD", "cat_zh": "训练与 RLCD", "title": "OpenJev-RLCD: A Working RLCD Implementation", "authors": "Zhimin Gao, Pichao Wang", "arxiv": "arXiv:2609.38850", "finding_en": "First open two-stage calibrate-then-reinforce RLCD algorithm with unbiased estimators, negative results, and 81% Cov@5% on GSM8K-Verify (vs 19% GRPO).", "finding_zh": "首个完整开源两阶段“先校准后强化”RLCD 算法与无偏梯度估计器，GSM8K-Verify 5%风险覆盖率达 81%（GRPO 仅 19%）。", "url": "https://arxiv.org/abs/2609.38850"},
        {"id": "P17", "date": "2026-09-29", "category": "Multimodal & Regional", "cat_zh": "多模态与多语种", "title": "From Text Decisions to Pixels (PixelJev) & Chinese-Jev", "authors": "arXiv:2609.29283 / 2609.36965", "arxiv": "arXiv:2609.29283", "finding_en": "Native-image decision interface & Chinese encoder-only model (10M pretrain + CJ-Bench); accuracy gains do not automatically calibrate vision.", "finding_zh": "将决策接口拓展至原生视觉（PixelJev）与千万级中文编码器（Chinese-Jev），并提示准确率提升不等价于校准改善。", "url": "https://arxiv.org/abs/2609.29283"},
        # October 2026 Architecture & Method Wave
        {"id": "P18", "date": "2026-10-02", "category": "Control & Readout", "cat_zh": "控制与读出", "title": "Code Owns the Simulation, Jev Owns the Evaluation & LLM-as-Jev", "authors": "arXiv:2610.01834 / 2610.02076", "arxiv": "arXiv:2610.01834", "finding_en": "Jev fails at internal physics simulation but becomes an expert controller when code supplies lookahead; KL-anchored tuning preserves chat.", "finding_zh": "决策模型不擅长内部物理推演，但由代码负责前瞻模拟、模型负责评估即可成为专家控制器。", "url": "https://arxiv.org/abs/2610.01834"},
        {"id": "P19", "date": "2026-10-18", "category": "Architecture", "cat_zh": "核心架构", "title": "Jeva: System One Models from First Principles", "authors": "Qi Li, Xinchao Wang (NUS)", "arxiv": "arXiv:2610.18773v2", "finding_en": "Independent option encoding + 1-layer state-only decision stack (13.37M params) + explicit coverage null gate → exact permutation equivariance & 27.98× cache speedup.", "finding_zh": "从第一性原理重构 System One：独立候选编码+仅更新状态的决策栈（13.37M）+显式 Null 覆盖门，实现精确置换等变与 27.98× 热缓存加速。", "url": "https://arxiv.org/abs/2610.18773v2"},
        {"id": "P20", "date": "2026-10-19", "category": "Test-Time Scaling", "cat_zh": "测试时扩展", "title": "P(Yes): Test-Time Scaling of Decision Models", "authors": "arXiv:2610.25474", "arxiv": "arXiv:2610.25474", "finding_en": "Training-free search proposing full answers and optimizing P(Yes) lifts Qwen3.8-27B from 2→30/128 exact puzzles across four decision models.", "finding_zh": "免训练测试时搜索生成完整候选并最大化决策模型 P(Yes)，将 Qwen3.8-27B 精确解谜数从 2 提升至 30/128。", "url": "https://arxiv.org/abs/2610.25474"},
        {"id": "P21", "date": "2026-10-20", "category": "Enterprise & Selective", "cat_zh": "企业级选择决策", "title": "Narrow Decision Models: A System-1 Architecture for Calibrated, Typed Decisions", "authors": "arXiv:2610.25553", "arxiv": "arXiv:2610.25553", "finding_en": "Organization-scoped System-1 model with explicit abstention thresholds (τ_p, τ); slashes Choice ECE 0.188→0.033 with human-escalation routing.", "finding_zh": "面向单一组织的窄域决策模型与双阈值拒答机制，将 Choice ECE 从 0.188 降至 0.033 并安全路由人工复核。", "url": "https://arxiv.org/abs/2610.25553"},
        {"id": "P22", "date": "2026-10-20", "category": "Multimodal & Calibration", "cat_zh": "多模态与校准", "title": "UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models", "authors": "arXiv:2610.25784", "arxiv": "arXiv:2610.25784", "finding_en": "Unifies text/image/video; introduces CORA calibration without RL and benchmarks 5 RLCD variants showing 4 of 5 worsen visual ECE.", "finding_zh": "统一文本/图像/视频三模态决策，提出无 RL 的 CORA 校准，并实证 5 种 RLCD 变体中有 4 种会恶化视觉校准。", "url": "https://arxiv.org/abs/2610.25784"},
        {"id": "P23", "date": "2026-10-24", "category": "Agent Evaluation", "cat_zh": "智能体评测", "title": "Good Judgment, Bad Advice (Terminal-Bench Controller Study)", "authors": "arXiv:2610.24649", "arxiv": "arXiv:2610.24649", "finding_en": "Pre-specified Terminal-Bench study showing a Jev controller raised agent cost 19% at identical pass rate — worse than a placebo.", "finding_zh": "预注册 Terminal-Bench 实证显示盲目接入决策控制器反而使智能体成本上升 19% 且通过率无改善。", "url": "https://arxiv.org/abs/2610.24649"},
        # November 2026 RL, Safety, Multimodal & Mechanistic Wave
        {"id": "P24", "date": "2026-11-05", "category": "Multi-Agent & Behavioral", "cat_zh": "多智能体与行为偏差", "title": "TandemBench & Nudging Decision Models", "authors": "arXiv:2611.05827 / 2611.09264", "arxiv": "arXiv:2611.09264", "finding_en": "40 decision models sit near chance on multi-agent optimality; digital defaults steer System-1 models 97.5–99.9% vs 47–49% for reasoning agents!", "finding_zh": "40 款模型在多智能体最优性检验接近随机；默认选项可操纵 System-1 模型 97.5–99.9% 的选择（推理型智能体仅 47–49%）。", "url": "https://arxiv.org/abs/2611.09264"},
        {"id": "P25", "date": "2026-11-09", "category": "Explainability & Audit", "cat_zh": "可解释性与审计", "title": "Can the Confidence and Decisions of System 1 Models Be Trusted?", "authors": "arXiv:2611.12521", "arxiv": "arXiv:2611.12521", "finding_en": "Open deterministic audit benchmark measuring calibration under label-preserving perturbations, cross-question interference, and attribution faithfulness.", "finding_zh": "提出开放确定性审计基准，系统评估标签保持扰动下的校准稳定性、跨问题干扰与归因忠实度。", "url": "https://arxiv.org/abs/2611.12521"},
        {"id": "P26", "date": "2026-11-18", "category": "RL Rewards (RLCD Successor)", "cat_zh": "RL 奖励（RLCD 演进）", "title": "Calibrated Decision Rewards (RLCDR)", "authors": "arXiv:2611.25135", "arxiv": "arXiv:2611.25135", "finding_en": "Converts an LLM into a 1-pass order-debiased decision judge (~100-label calibration) as a reference-free RL reward matching answer-key training on MATH.", "finding_zh": "将 LLM 转为单次前向顺序去偏决策判官（仅需约百条标注校准）作为无参考 RL 奖励，在 MATH 上媲美标准答案训练且无奖励作弊。", "url": "https://arxiv.org/abs/2611.25135"},
        {"id": "P27", "date": "2026-11-20", "category": "RL Process Rewards", "cat_zh": "过程奖励模型", "title": "DM-PRM: Credit Assignment Has Been Addressed via Decision Models", "authors": "arXiv:2611.27068", "arxiv": "arXiv:2611.27068", "finding_en": "Zero-shot decision model used as Process Reward Model lifts GRPO on ALFWorld by +20 points on a 1.5B policy, beating GiGPO/HGPO/GraphGPO.", "finding_zh": "零样本将决策模型用作过程奖励模型（PRM），使 1.5B 策略在 ALFWorld 上 GRPO 暴涨 20+ 分，验证“判断与行动分离”。", "url": "https://arxiv.org/abs/2611.27068"},
        {"id": "P28", "date": "2026-11-21", "category": "Safety & Adversarial", "cat_zh": "安全与对抗", "title": "Same Facts, Different Decision & Too Fast to Doubt?", "authors": "arXiv:2611.27016 / 2611.27679", "arxiv": "arXiv:2611.27679", "finding_en": "2-shot prompt injection succeeds 81.2% against Jev-like models (small CoT blocks most); fact-invariant framing flips ~1/3 (blocked by Provenance Gate).", "finding_zh": "两样本提示注入对 Jev 类模型成功率高达 81.2%（少量 CoT 可大幅拦截）；等事实话术翻转 1/3 决策（可用 Provenance Gate 防御）。", "url": "https://arxiv.org/abs/2611.27679"},
        {"id": "P29", "date": "2026-11-22", "category": "Multimodal Coherence", "cat_zh": "视觉位置与一致性", "title": "Where the Image Sits, VisualJevBench & Coherent Vision Decision Probabilities", "authors": "arXiv:2611.28535 / 2611.25435 / 2611.30096", "arxiv": "arXiv:2611.28535", "finding_en": "Image suffix placement flips 41% of Jev vision decisions; vision decision models are systematically under-additive across all scales.", "finding_zh": "图像置于后缀会导致 41% 决策翻转（正反双读可修复）；视觉决策模型在各参数规模均存在系统性欠可加性。", "url": "https://arxiv.org/abs/2611.28535"},
        {"id": "P30", "date": "2026-11-24", "category": "Architecture & Coherence", "cat_zh": "架构与变形测试", "title": "Reducing Order Sensitivity via Tree Attention & JevBench Metamorphic Testing", "authors": "arXiv:2611.31174 / 2611.31533", "arxiv": "arXiv:2611.31174", "finding_en": "Parallel-branch tree attention achieves order invariance (≤1.1 pts) training-free; 50 metamorphic relations reveal widespread additivity failure.", "finding_zh": "并行分支树注意力免训练即可将顺序敏感度压至 ≤1.1 分；50 项变形关系测试暴露普遍的概率可加性违背。", "url": "https://arxiv.org/abs/2611.31174"},
        {"id": "P31", "date": "2026-11-26", "category": "Multilingual & Replay", "cat_zh": "多语种与错误相关", "title": "Lost in Translation, Not in Confidence & DecisionReplay", "authors": "arXiv:2611.33307 / 2611.34627", "arxiv": "arXiv:2611.34627", "finding_en": "25 models across 14 languages lose accuracy while confidence falls only half as much; across 17 commercial models, 72% share the exact same wrong option.", "finding_zh": "25 款模型跨 14 种语言准确率下滑但置信度仅降一半；17 款商用模型在错题上有 72% 选择同一个错误选项。", "url": "https://arxiv.org/abs/2611.34627"},
        {"id": "P32", "date": "2026-11-27", "category": "Applications & Control", "cat_zh": "检索重排与 AI 控制", "title": "Decision Models as Rerankers, Gleipnir & Jevidence", "authors": "arXiv:2611.35121 / 2611.35673 / 2611.36493", "arxiv": "arXiv:2611.35121", "finding_en": "Best decision models match commercial rerankers at 20–45% cost; Gleipnir 27B cuts AI-control monitor cost 229×; Jevidence extracts evidence spans in-pass (+2–7% latency).", "finding_zh": "决策模型以 20–45% 成本媲美商用重排器；Gleipnir 将监控成本降至 1/229；Jevidence 同次前向仅增 2–7% 时延即输出证据片段。", "url": "https://arxiv.org/abs/2611.35121"},
        {"id": "P33", "date": "2026-11-28", "category": "Security & Empirical", "cat_zh": "安全漏洞与工程经验", "title": "Fast Decisions, Hidden Risks & Rules of Thumb for Decision Models", "authors": "arXiv:2611.38709 / 2611.39712", "arxiv": "arXiv:2611.38709", "finding_en": "Measurement study of 1,359 vulnerabilities across 523 System One apps (17 types, 34 root causes); screening 60 prompt tweaks shows 1-line descriptions & kNN examples help while personas don't.", "finding_zh": "实证剖析 523 个 System One 应用中的 1,359 处安全漏洞；60 项提示微调测试表明单行选项描述与近邻示例有效，人设与礼貌词无效。", "url": "https://arxiv.org/abs/2611.38709"},
        {"id": "P34", "date": "2026-11-29", "category": "Mechanistic & Robustness", "cat_zh": "机理审计与克隆鲁棒", "title": "One Offset, Many Models & Clone-Invariant Choice Heads", "authors": "arXiv:2611.39674 / 2611.39947", "arxiv": "arXiv:2611.39674", "finding_en": "Weight-space audit of 31 open releases reveals ONE constant prompt-independent offset explains most gains; 5 paraphrased wrong clones drop accuracy 96%→57%.", "finding_zh": "31 款开源权重的参数空间审计揭示：单个与输入无关的常量偏移解释了大部分增益；5 个改写错误克隆选项使准确率从 96% 跌至 57%。", "url": "https://arxiv.org/abs/2611.39674"},
        # December 2026 Latest Frontier
        {"id": "P35", "date": "2026-12-01", "category": "Calibration & Data", "cat_zh": "校准审计与语义查询", "title": "Confident, Not Calibrated; Do Semantic Query Engines Need LLMs? & Data Selection Audit", "authors": "arXiv:2612.00235 / 2612.00949 / 2612.01182", "arxiv": "arXiv:2612.00949", "finding_en": "9B decision model matches/beats 120B LLM on SemBench at 1/12th cost; plain option readout matches hosted Jev for data selection; Laya audit exposes 28% order stability.", "finding_zh": "9B 决策模型以 1/12 成本在 SemBench 持平或超越 120B LLM；纯读出在数据筛选上媲美托管 Jev；Laya 审计揭示 28% 顺序稳定性。", "url": "https://arxiv.org/abs/2612.00949"},
        {"id": "P36", "date": "2026-12-03", "category": "Audio & Option Scaling", "cat_zh": "音频与大候选扩展", "title": "Optio-Audio-Jev: Option-Count-Free Readout for Audio Decision Models", "authors": "arXiv:2612.04027", "arxiv": "arXiv:2612.04027", "finding_en": "One-token-per-option readout holds strong accuracy at 50+ audio options where Jev-style fixed heads collapse.", "finding_zh": "每选项单 token 的无数量上限读出结构，在 50+ 音频候选集上仍保持稳健，突破 Jev 式固定槽位头的退化瓶颈。", "url": "https://arxiv.org/abs/2612.04027"}
    ]

    # Timeline Milestones (1950 -> 2026-12-04)
    timeline = [
        {"date": "1950", "era": "Prehistory", "lane": "Training & Math", "title_en": "Brier Score", "title_zh": "Brier 评分规则", "desc_en": "Glenn Brier defines the strictly proper quadratic probability score.", "desc_zh": "严格适当二次概率评分规则确立，成为 76 年后 RLCD 的核心数学基石。", "score": None, "url": "https://doi.org/10.1175/1520-0493(1950)078%3C0001:VOFEIT%3E2.0.CO;2"},
        {"date": "1992", "era": "Prehistory", "lane": "Training & Math", "title_en": "REINFORCE Policy Gradient", "title_zh": "REINFORCE 策略梯度", "desc_en": "Score-function estimator later paired with pathwise gradients in OpenJev-RLCD.", "desc_zh": "分数函数梯度估计器，为后来两阶段推理强化提供数学工具。", "score": None, "url": "https://doi.org/10.1007/BF00992696"},
        {"date": "2017", "era": "Calibration", "lane": "Training & Math", "title_en": "Transformer & Neural Calibration", "title_zh": "Transformer 与神经网络校准", "desc_en": "Guo et al. formalize ECE & Temperature Scaling; Vaswani et al. introduce attention.", "desc_zh": "Guo 等人提出 ECE 与温度缩放；Transformer 确立现代骨干架构。", "score": None, "url": "https://arxiv.org/abs/1706.04599"},
        {"date": "2022–2025", "era": "Post-Training", "lane": "Training & Math", "title_en": "STaR, GRPO & Modern Open Backbones", "title_zh": "STaR、GRPO 与现代开源底座", "desc_en": "Rationale RLVR (DeepSeekMath) and Qwen3/Gemma-4 hybrid backbones set the stage.", "desc_zh": "推理链强化学习与 Qwen3/Gemma-4 混合底座为决策后训练铺平道路。", "score": None, "url": "https://arxiv.org/abs/2402.03300"},
        {"date": "2026-09-15", "era": "Genesis", "lane": "Hosted APIs", "title_en": "TypeSafe AI Launches Jev (System One)", "title_zh": "TypeSafe AI 发布 Jev（System One 开篇）", "desc_en": "First commercial zero-decode typed decision API ($0.042/M input, free output, Choice/Score/Noul).", "desc_zh": "全球首个商用零解码类型化决策模型 API，引爆行业浪潮。", "score": 60.24, "url": "https://typesafe.ai/blog/introducing-system-one-models-and-jev"},
        {"date": "2026-09-17", "era": "Genesis", "lane": "Open Models", "title_en": "Jev Unmasked & Laya / vLLM-SR Wave", "title_zh": "黑盒架构解析与 Laya / vLLM-SR 开源起势", "desc_en": "Archer Hume probes shared-prefix isolation; Laya (ModernBERT) & vLLM-SR Decision 1.0/2.0 launch.", "desc_zh": "黑盒实验提出共享前缀分支假说；Laya 双向编码器与 vLLM-SR Decision 1.0/2.0 接连登场。", "score": None, "url": "https://archerhume.com/posts/jevs-architecture-unmasked"},
        {"date": "2026-09-30", "era": "Open RLCD", "lane": "Training & Math", "title_en": "OpenJev-RLCD & First Audit Papers", "title_zh": "OpenJev-RLCD 与首批独立审计论文", "desc_en": "Two-stage calibrate-then-reinforce RLCD published alongside JevAdvBench, Beyond Calibration & 346K-req eval.", "desc_zh": "首个公开两阶段 RLCD 算法发表，同期 JevAdvBench 与概率公理审计揭示边界。", "score": None, "url": "https://arxiv.org/abs/2609.38850"},
        {"date": "2026-10-05", "era": "Big Tech Enters", "lane": "Hosted APIs", "title_en": "Clef, Perplexity, OpenAI Luna & Microsoft-Decision-1", "title_zh": "Cloudflare、Perplexity、OpenAI 与微软全面入局", "desc_en": "Perplexity halves price to $0.02/M + Apache-2.0 weights; OpenAI Decisions API (GPT-6 Luna) enters beta Oct 6; MS Decision-1 Oct 9.", "desc_zh": "Perplexity 将价格砍半至 $0.02/M 并开源权重；OpenAI Decisions API 与微软 Decision-1 密集亮相。", "score": 62.75, "url": "https://jev101.org/decision-model-api"},
        {"date": "2026-10-10", "era": "Architecture Leap", "lane": "Open Models", "title_en": "vLLM-SR Decision 3.0 (d3) & Kev 1.0", "title_zh": "vLLM-SR Decision 3.0（d3）与 Kev 1.0", "desc_en": "d3 (partial non-causal 27B + 255-code FP32 head, text/image/video) hits #1 on DI 0.3.2 at 66.26; Kev 1.0 ships 0.8B–27B CUDA/MLX.", "desc_zh": "d3 以局部非因果混合底座+255槽位头登顶 DI 0.3.2（66.26）；Kev 1.0 发布全尺寸 CUDA/MLX 家族。", "score": 66.26, "url": "https://vllm-sr.ai/docs/model-runtime/supported-models/decision-3/overview/"},
        {"date": "2026-10-18", "era": "First Principles", "lane": "Open Models", "title_en": "Jeva-4B & UniJev (CORA)", "title_zh": "Jeva-4B 与 UniJev（CORA 三模态校准）", "desc_en": "NUS proves exact permutation symmetry + 27.98× option cache + null gate; UniJev separates SFT accuracy from CORA visual calibration.", "desc_zh": "NUS 提出独立候选记忆与显式 Null 门；UniJev 拆解多模态准确率与校准目标。", "score": 69.0, "url": "https://arxiv.org/abs/2610.18773v2"},
        {"date": "2026-11-10", "era": "Ecosystem & Multimodal", "lane": "Runtimes & SDKs", "title_en": "HF pipeline('decision'), Gemini Decision 1 & MS Decision-1.1 GA", "title_zh": "HF 官方支持、Gemini Decision 1 与微软 1.1 GA", "desc_en": "Hugging Face adopts 'decision model' standard; Google launches 262K 5-modality Gemini Decision 1 (1,000 Qs/call); Microsoft 1.1 GA on Gemma-4-26B-A4B.", "desc_zh": "Hugging Face 推出 pipeline('decision')；Google 发布五模态 262K 窗口 Gemini Decision 1；微软 1.1 正式商用。", "score": 71.9, "url": "https://huggingface.co/blog/decision"},
        {"date": "2026-11-20", "era": "RL Integration & System 1.5", "lane": "Training & Math", "title_en": "RLCDR, DM-PRM, Jeveration & System 1.5", "title_zh": "RLCDR、DM-PRM、Jeveration 与 System 1.5", "desc_en": "Decision models become reference-free RL rewards (RLCDR) and +20-pt PRMs (DM-PRM); Jeveration generates 512×512 images in 78 ms; inkling-2 merges loops + conformal gating.", "desc_zh": "决策模型反哺强化学习奖励（RLCDR/DM-PRM）；Jeveration 78ms 单次生成图像；循环深度与决策门控合流。", "score": 73.86, "url": "https://arxiv.org/abs/2611.27068"},
        {"date": "2026-12-04", "era": "Scientific Reckoning", "lane": "Benchmarks & Audits", "title_en": "Decision Index 0.4.1 (363 Models, REAX 1.4 @ 74.78) & Deep Audits", "title_zh": "Decision Index 0.4.1（363 模型，REAX 1.4 达 74.78）与深度机理审计", "desc_en": "DI 0.4.1 moves to 100% private Full score; AA DI v2.1 led by Liquid d1.3-ultra (76.4); Nov–Dec papers expose constant-offset gains, 81% injection, clone vulnerability & 1,359 app flaws.", "desc_zh": "DI 0.4.1 全量切换至私有测试集防刷榜；Liquid d1.3-ultra 领跑 AA 榜；深度审计揭示单常量偏移、提示注入与克隆漏洞。", "score": 74.78, "url": "https://huggingface.co/spaces/multimodalart/jev-decision-index"}
    ]

    # SOTA Progression Curve (verified Decision Index milestones)
    sota_trajectory = [
        {"date": "2026-09-15", "label": "Jev 1.14 (Ref)", "score": 60.24, "note": "TypeSafe hosted reference"},
        {"date": "2026-10-15", "label": "Perplexity v1.1 27B", "score": 62.75, "note": "DI 0.3.2 top-6"},
        {"date": "2026-10-15", "label": "vLLM-SR d3 27B", "score": 66.26, "note": "DI 0.3.2 #1 (partial non-causal)"},
        {"date": "2026-10-20", "label": "vLLM-SR d3-turbo 27B", "score": 69.00, "note": "Oct 20 leader"},
        {"date": "2026-11-04", "label": "KnowLine 31B Gen1", "score": 71.90, "note": "Gemma-4-31B wave"},
        {"date": "2026-11-12", "label": "karpo-decision-31B", "score": 73.86, "note": "Top single-model (94.3 ms)"},
        {"date": "2026-12-04", "label": "REAX 1.4 (Ensemble)", "score": 74.78, "note": "DI 0.4.1 #1 (1.86% ECE, 88.6B)"}
    ]

    # Artificial Analysis Decision Index v2.1 highlights (verified 2026-12-02)
    aa_highlights = [
        {"model": "Claude Haiku 5.5 (max effort, LLM ref)", "maker": "Anthropic", "score": 76.5, "brier": 0.205, "cost_1m_tasks": "$6,218", "latency": "32,000 ms", "note": "47× cost & 169× slower than d1.3-ultra"},
        {"model": "d1.3-ultra (#1 Decision Model)", "maker": "Liquid AI", "score": 76.4, "brier": 0.148, "cost_1m_tasks": "$133", "latency": "191 ms", "note": "Matches max-effort LLM at 2.1% cost"},
        {"model": "Bison 31B (Best Calibrated)", "maker": "Base Labs", "score": 73.3, "brier": 0.141, "cost_1m_tasks": "Hosted", "latency": "—", "note": "Best Brier (0.141) & #1 When2Call (98.4)"},
        {"model": "Microsoft-Decision-1.1", "maker": "Microsoft", "score": 68.0, "brier": None, "cost_1m_tasks": "$0.042/M in", "latency": ">2× v1", "note": "Gemma-4-26B-A4B MoE, up +6 vs v1"},
        {"model": "Gemini Decision 1", "maker": "Google", "score": 66.3, "brier": None, "cost_1m_tasks": "$0.10/M in", "latency": "150–250 ms", "note": "Tied #1 AA-Omniscience (66.3), 5 modalities"},
        {"model": "Celeris-1.1 Decision (Fastest)", "maker": "Celeris", "score": 62.0, "brier": None, "cost_1m_tasks": "Hosted", "latency": "61 ms", "note": "Fastest measured on AA DI v2.1"}
    ]

    # 6 Interactive Architecture Plates
    architecture_plates = [
        {
            "id": "jeva",
            "title_en": "Jeva-4B · Independent Option Memory + State-Only Stack",
            "title_zh": "Jeva-4B · 独立候选记忆 + 仅更新状态的决策栈",
            "family": "F3",
            "base": "Qwen3.5-4B (24 Gated-Linear + 8 Full-Attn)",
            "evidence": "E1 Verified (Local code + CPU param count: 13,370,117 core)",
            "delta_en": "Shared backbone encodes State & each Option independently → 2560→768 projections (L2-norm options only) → 1-layer 8-head cross-attn updates ONLY state z_0→z_1 → dot-product + coverage sigmoid ρ gives exact null probability p_⊥ = 1−ρ.",
            "delta_zh": "共享骨干分别独立编码状态与每个候选 → 双 2560→768 投影（仅候选单位化）→ 1 层 8 头交叉注意力仅更新请求状态 z_0→z_1 → 点积打分 + 覆盖门 ρ 输出显式无答案概率 p_⊥ = 1−ρ。",
            "properties": ["Exact Permutation Equivariance", "Arbitrary K Scalability", "Explicit Null Gate (Open-Set)", "2-Level Option K/V Cache (27.98× warm)"],
            "properties_zh": ["严格数学置换等变", "动态候选数 K 扩展", "显式 Null 无答案门", "两级候选 K/V 缓存（27.98× 热加速）"],
            "tradeoff_en": "Trades token-level state×option cross-attention for cross-request option memory reuse; still re-encodes each new state.",
            "tradeoff_zh": "以牺牲部分 token 级细粒度交互换取跨请求候选记忆复用；每个新请求仍需编码一次 state。"
        },
        {
            "id": "d3",
            "title_en": "vLLM-SR D3 · Partial Non-Causal Hybrid + 255-Code FP32 Head",
            "title_zh": "vLLM-SR D3 · 局部非因果混合底座 + 255 槽位 FP32 头",
            "family": "F3 + F4",
            "base": "Qwen3.8-27B (48 Causal DeltaNet + 16 Non-Causal Full-Attn + 27-Layer Vision)",
            "evidence": "E1 Verified (Local config, d3_runtime.py, vllm-srun registry)",
            "delta_en": "Lifts causal mask ONLY on the 16 full-attention layers (48 Gated DeltaNet layers stay causal); replaces 248K vocab LM head with a 255×5120 FP32 code matrix (1.31M params); processes text + 1.64M px images + 32-frame video.",
            "delta_zh": "仅在 16 层 full-attention 解除因果掩码（48 层 Gated DeltaNet 保持因果）；以 255×5120 FP32 码表头（1.31M）取代 24.8 万词表头；原生支持图文与 32 帧视频。",
            "properties": ["Text + Image + Video", "FP32 Exact Readout", "NVFP4 / FP8 / AWQ Ready", "0.6B Edge to 27B Ultra"],
            "properties_zh": ["图文视频全模态", "FP32 精确读出防精度漂移", "支持 NVFP4/FP8/AWQ 量化", "0.6B 端侧至 27B 旗舰全谱系"],
            "tradeoff_en": "Bidirectional full-attention entangles state with question tokens, so each question runs as its own batched sequence rather than a shared KV prefix.",
            "tradeoff_zh": "非因果注意力使 state 受问题影响，无法简单跨问题共享高层 KV 前缀，需按问题独立构造批序列。"
        },
        {
            "id": "kev",
            "title_en": "Kev 1.0 · Shared-Prefix Causal Tree + Pointer Head",
            "title_zh": "Kev 1.0 · 共享前缀因果树 + Pointer 读出头",
            "family": "F3 + F4",
            "base": "Qwen3.5-0.8B/4B/9B (Adapter) & Qwen3.8-27B (Full FT)",
            "evidence": "E1 Verified (Local kev repo + HF model cards)",
            "delta_en": "Encodes long document state ONCE (up to 65K tokens on 27B), then forks isolated causal branches per question so questions cannot leak into each other; scores options via 2.62M pointer head + fitted temperature T.",
            "delta_zh": "长文档状态仅编码一次（27B 验证至 65K 上下文），随后为每个问题分叉出互相隔离的因果分支；通过 2.62M Pointer 头与验证集拟合温度 T 输出校准概率。",
            "properties": ["True Shared-State Prefix", "Question Isolation Mask", "65K Validated Context", "CUDA + Apple Silicon MLX"],
            "properties_zh": ["真正共享状态前缀", "问题间零泄漏掩码隔离", "65K 实测有效上下文", "原生支持 CUDA 与 Apple MLX"],
            "tradeoff_en": "Causal branch representation can still suffer option-order bias compared to tree-parallel option branches or Jeva.",
            "tradeoff_zh": "分支内仍为因果编码，选项顺序偏置高于树并行选项分支或 Jeva。"
        },
        {
            "id": "laya",
            "title_en": "Laya · Bidirectional Encoder + Marker Decision Transformer",
            "title_zh": "Laya · 双向编码器 + 标记位决策 Transformer",
            "family": "F2",
            "base": "ModernBERT-large (421M EN) / mmBERT-base (322M 100+ langs)",
            "evidence": "E1/E3 Verified (Local laya repo + arXiv:2612.00235 audit)",
            "delta_en": "Script/language router selects English vs Multilingual encoder; inserts typed question embeddings + 2-layer decision Transformer over option markers; ships ONNX, CoreML/ANE, MLX, and C++ runtimes.",
            "delta_zh": "语言路由器动态分发至英文或百语种双向编码器；叠加题型嵌入与 2 层决策 Transformer 在候选标记位打分；全面支持 ONNX/CoreML/MLX/C++。",
            "properties": ["5.8–33 ms Ultra-Low Latency", "100+ Languages", "CPU / Apple Neural Engine", "Domain FT lifts 36%→77%"],
            "properties_zh": ["5.8–33 ms 极致低时延", "原生支持 100+ 语言", "纯 CPU / 苹果神经引擎运行", "领域微调可从 36% 跃升至 77%"],
            "tradeoff_en": "Low zero-shot generalist score (9.21 on DI 0.4.1); Dec 2026 audit revealed 28% order stability across 11 orders — must fine-tune & recalibrate per domain.",
            "tradeoff_zh": "通用零样本得分较低（DI 0.4.1 仅 9.21）；2026-12 审计暴露跨序稳定性仅 28%，务必按业务域微调并重校准。"
        },
        {
            "id": "rlcd",
            "title_en": "OpenJev-RLCD · Two-Stage Calibrate-Then-Reinforce",
            "title_zh": "OpenJev-RLCD · 两阶段“先校准后强化”训练范式",
            "family": "F5",
            "base": "Qwen3-1.7B (No architectural surgery; LM-head readout)",
            "evidence": "E1 Verified (Local openjev-rlcd repo + exact-enumeration tests)",
            "delta_en": "Samples M rationales, reads option softmax after 'Answer:'. Stage 1 trains post-rationale readout with pathwise Brier gradient only; Stage 2 adds REINFORCE (sf=0.3, LOO baseline, KL β=0.04 anchored at Stage 1).",
            "delta_zh": "每题采样 M 条推理链并在 Answer: 后读取候选分布。阶段一仅用路径梯度对 Brier 校准读出；阶段二以阶段一为 KL 锚点（β=0.04），叠加 LOO 基线 REINFORCE 优化推理过程。",
            "properties": ["Separates Calibration & Reasoning", "81% Cov@5% vs 19% GRPO", "Unbiased Gradient Estimators", "Documented Failure Modes"],
            "properties_zh": ["解耦概率校准与推理强化", "5%风险覆盖率 81% vs GRPO 19%", "无偏梯度估计器严格验算", "完整公开负向失败边界"],
            "tradeoff_en": "Still generates rationale tokens at deployment (NOT zero-decode); without KL anchor, per-rationale RL learns to turn off reasoning!",
            "tradeoff_zh": "部署时仍需生成推理文字（非零解码）；若缺少 KL 锚点，单轨迹 RL 会学会直接关闭思考过程。"
        },
        {
            "id": "granite_s15",
            "title_en": "Next-Gen Hybrid · Shared-KV aLoRA & System 1.5 Escalation",
            "title_zh": "下一代混合范式 · 共享 KV 热插拔 aLoRA 与 System 1.5 升级",
            "family": "F7 + F8",
            "base": "IBM Granite Switch 4.1-8B & inkling-2-mini-decision (Looped)",
            "evidence": "E2 Verified (Oct–Nov 2026 releases)",
            "delta_en": "Unifies System 1 & System 2 in one serving engine: Granite Switch hot-swaps a decision aLoRA directly over the chat KV cache; inkling-2-mini pairs looped-transformer adaptive depth with conformal risk control to escalate uncertain cases.",
            "delta_zh": "在单一引擎内融合 System 1 与 System 2：Granite Switch 直接在对话 KV 缓存上热切换决策 aLoRA；inkling-2-mini 将循环深度与共形风险控制结合，仅在不确定时升级至 System 2。",
            "properties": ["Zero-Copy KV Reuse", "Conformal Risk Guarantees", "Adaptive Recurrent Depth", "Prompt-Injection CoT Fallback"],
            "properties_zh": ["对话与决策零拷贝共享 KV", "共形风险控制理论保障", "循环层自适应计算深度", "遇注入风险自动切换短 CoT"],
            "tradeoff_en": "Requires careful SLA budgeting (escalation rate × System-2 latency) and calibrated escalation gates.",
            "tradeoff_zh": "需要精细管理升级比例与尾延迟预算，且升级门控高度依赖前置置信度校准质量。"
        }
    ]

    # 12 Evidence-Tested Frontier Trends & Falsifiable Predictions (2026 -> 2027)
    trends = [
        {
            "id": "T01",
            "title_en": "From 'Zero-Decode Hype' to Architectural Convergence (Gemma-4-31B & Qwen3.8-27B Dominance)",
            "title_zh": "从“零解码热潮”走向骨干收敛：Gemma-4-31B 与 Qwen3.8-27B 主导精度前沿",
            "evidence": "In DI 0.4.1 (363 models), Gemma-4-31B-it and Qwen3.8-27B power 19 of the top 20 single models; scores climbed from 60.24 (Jev Sep) to 74.78 (REAX Dec) in 80 days.",
            "evidence_zh": "在 DI 0.4.1（363 模型）中，前 20 名单模型有 19 个基于 Gemma-4-31B-it 或 Qwen3.8-27B；80 天内榜首分从 60.24 飙升至 74.78。",
            "falsifier_en": "Falsified if a non-autoregressive native encoder (<2B) beats 70+ Full on private unseen domains without distillation from 30B+ decoders.",
            "falsifier_zh": "若 <2B 原生双向编码器在无大模型蒸馏下于私有新域突破 70+ Full，则该判断被证伪。"
        },
        {
            "id": "T02",
            "title_en": "The Commoditization of Hosted Decision Pricing ($0.02–$0.10/M Input, Free Output)",
            "title_zh": "托管决策 API 价格迅速商品化（$0.02–$0.10/M 输入，输出全免）",
            "evidence": "All major hyperscalers (OpenAI, Google, Microsoft, Perplexity, Liquid, TypeSafe) converged on input-only billing — 20× to 75× cheaper than generative LLM judges.",
            "evidence_zh": "OpenAI、Google、微软、Perplexity、Liquid 与 TypeSafe 全部收敛至“仅按输入计费、输出免费”，比生成式 LLM Judge 便宜 20–75×。",
            "falsifier_en": "Falsified if major vendors re-introduce output/reasoning token surcharges for default single-pass decision endpoints.",
            "falsifier_zh": "若主流厂商在默认单次前向决策接口重新引入输出或思考 token 计费，则被证伪。"
        },
        {
            "id": "T03",
            "title_en": "Standardization of the Control Plane: /v1/systemone, HF pipeline('decision') & OpenTelemetry",
            "title_zh": "推理与观测控制面标准化：/v1/systemone、HF pipeline 与 OpenInference",
            "evidence": "Nov–Dec 2026 brought native support in Hugging Face Transformers, SGLang, Ollama, llama.cpp, MediaPipe, NVIDIA Switchyard, Spring AI, BAML, and Arize OpenInference decision.* spans.",
            "evidence_zh": "11–12 月期间，HF Transformers、SGLang、Ollama、llama.cpp、MediaPipe、NVIDIA Switchyard、Spring AI、BAML 与 OpenInference 全面原生接入决策原语。",
            "falsifier_en": "Falsified if vendor schema fragmentation (noul vs predicate vs custom JSON) prevents portable multi-provider routers like OpenRouter Decisions.",
            "falsifier_zh": "若厂商原语命名与语义分裂导致跨厂商路由（如 OpenRouter Decisions）无法保持行为可移植，则被证伪。"
        },
        {
            "id": "T04",
            "title_en": "The Mechanistic Reckoning: Constant Offsets & Baseline Honesty",
            "title_zh": "机理清算期到来：单常量偏移与公平基线成为硬门槛",
            "evidence": "arXiv:2611.39674 found one prompt-independent offset explains most gains across 31 open releases; arXiv:2612.01182 showed plain option readout matches hosted Jev on data selection.",
            "evidence_zh": "arXiv:2611.39674 发现 31 款开源权重的大部分增益来自单个常量偏移；2612.01182 证明纯选项读出在数据筛选上即可媲美托管 Jev。",
            "falsifier_en": "Falsified if controlled ablations consistently demonstrate >5 pt gains over matched-backbone option readout after removing constant logit offsets.",
            "falsifier_zh": "若剔除常量 logit 偏移后，决策专用微调在同等底座对照下仍普遍领先纯读出 >5 分，则被证伪。"
        },
        {
            "id": "T05",
            "title_en": "Separating Accuracy from Calibration: Beyond Naïve RLCD",
            "title_zh": "准确率与校准解耦：超越泛化滥用的“RLCD”标签",
            "evidence": "UniJev (2610.25784) proved 4 of 5 RLCD variants worsen visual ECE while supervised CORA improves it; OpenJev-RLCD proved Stage-1 calibration must precede Stage-2 KL-anchored RL.",
            "evidence_zh": "UniJev 证实 5 种 RLCD 变体中有 4 种恶化视觉校准而监督式 CORA 有效；OpenJev-RLCD 证明必须先校准再带 KL 锚点强化。",
            "falsifier_en": "Falsified if a single-stage end-to-end RL objective reliably beats SFT+CORA on both accuracy and ECE across text, image, and video.",
            "falsifier_zh": "若单阶段端到端 RL 在图文视频三模态同时稳定击败 SFT+CORA 的准确率与 ECE，则被证伪。"
        },
        {
            "id": "T06",
            "title_en": "Structural Invariance Replaces Brute-Force Permutation Averaging",
            "title_zh": "结构不变性逐步取代暴力置换平均",
            "evidence": "Jeva's independent option memory + state-only stack and Tree-Attention (2611.31174) achieve exact or ≤1.1 pt order invariance without 2×–K× inference multipliers; Clone-Invariant heads (2611.39947) tackle synonym dilution.",
            "evidence_zh": "Jeva 独立候选记忆与树注意力（2611.31174）无需 2×–K× 重复前向即可消除顺序偏置；克隆不变头（2611.39947）开始攻克同义选项稀释。",
            "falsifier_en": "Falsified if structural invariance causes >3 pt private-domain accuracy drop vs full cross-attention + 2-pass reverse averaging.",
            "falsifier_zh": "若结构不变设计在私有新域持续落后于全交互+反序二读 >3 分，则被证伪。"
        },
        {
            "id": "T07",
            "title_en": "Decision Models Become the Engine of Agentic RL (RLCDR & DM-PRM)",
            "title_zh": "决策模型反哺 Agentic RL：成为高性价比无参考奖励与 PRM",
            "evidence": "RLCDR (2611.25135) matches ground-truth answer-key RL on MATH; DM-PRM (2611.27068) lifts 1.5B ALFWorld GRPO by +20 points zero-shot — proving judging and acting scale differently.",
            "evidence_zh": "RLCDR 在 MATH 上媲美真值答案 RL；DM-PRM 零样本将 ALFWorld GRPO 拉升 20+ 分，成为“判别快于生成”的最强证据。",
            "falsifier_en": "Falsified if policy models reliably reward-hack decision-model PRMs over long multi-thousand-step RL runs.",
            "falsifier_zh": "若在数千步长程 RL 训练中策略模型普遍学会对决策型 PRM 进行奖励作弊，则被证伪。"
        },
        {
            "id": "T08",
            "title_en": "The Rise of 'System 1.5': Adaptive Depth, Shared-KV aLoRA & Conformal Escalation",
            "title_zh": "“System 1.5”崛起：循环自适应深度、共享 KV aLoRA 与共形升级",
            "evidence": "Pure System 1 fails 81.2% of 2-shot prompt injections (2611.27679) and multi-step math; IBM Granite Switch (aLoRA KV sharing) and inkling-2-mini (looped conformal gating) unify fast/slow paths.",
            "evidence_zh": "纯 System 1 对两样本提示注入失守率高达 81.2%；Granite Switch 共享 KV 热切与 inkling-2 循环共形门控正打通快慢思考闭环。",
            "falsifier_en": "Falsified if pure single-pass models without thinking tokens match CoT-augmented System 1.5 on adversarial injection & multi-step verification.",
            "falsifier_zh": "若无思考 token 的纯单次前向模型在对抗注入与多步核验上追平 System 1.5，则被证伪。"
        },
        {
            "id": "T09",
            "title_en": "Omni-Modal Decisions Expand Beyond Text into Vision, Audio, Video, PDFs & Generation",
            "title_zh": "全模态爆发：从文本迈向视觉、流式音频、视频、PDF 乃至单步图像生成",
            "evidence": "Vision DI 0.4 already tracks 101 models (top 76.77); Gemini Decision 1 handles 5 modalities; Qwen-Audio-3.1-Jev & Optio-Audio-Jev tackle streaming audio; Jeveration generates 512×512 images in 78 ms.",
            "evidence_zh": "视觉决策榜已收录 101 款模型（榜首 76.77）；Gemini Decision 1 原生五模态；Qwen-Audio 与 Jeveration 将边界推至流式音频与 78ms 图像生成。",
            "falsifier_en": "Falsified if vision/audio suffix-flip and under-additivity flaws (2611.28535, 2611.30096) prevent production adoption outside narrow demos.",
            "falsifier_zh": "若视觉位置翻转（41%）与欠可加性缺陷长期无法修复导致生产落地受阻，则被证伪。"
        },
        {
            "id": "T10",
            "title_en": "Security Realism: Type Safety ≠ Permission Boundary",
            "title_zh": "安全现实主义：Schema 零报错绝不等于权限与安全边界",
            "evidence": "Fast Decisions, Hidden Risks (2611.38709) documented 1,359 vulnerabilities across 523 apps; Nudging (2611.09264) showed 97.5–99.9% default steering; Cisco skill-scanner saw 0.25–0.31 AUC.",
            "evidence_zh": "2611.38709 在 523 个应用中测出 1,359 处漏洞；默认选项可 97.5–99.9% 操纵决策；Cisco 恶意技能检测仅 0.25–0.31 AUC。",
            "falsifier_en": "Falsified if adversarial training + Provenance Gates reduce real-world injection & framing flips below 1% across unseen attack families.",
            "falsifier_zh": "若对抗训练与 Provenance Gate 能在未知攻击族上将翻转率稳定压至 1% 以下，则被证伪。"
        },
        {
            "id": "T11",
            "title_en": "Narrow Domain LoRAs & Vertical Specialists Outperform Giant Generalists on TCO",
            "title_zh": "窄域专精 LoRA 与垂直小模型在总拥有成本（TCO）上击败通用大模型",
            "evidence": "OTel-2.0-Decision (telecom) hit 1.8M–2.5M downloads; Narrow Decision Models (2610.25553) cut ECE 0.188→0.033; Jeff (0.8B + per-question LoRA) and Laya domain FT (36%→77%) prove domain adaptation wins.",
            "evidence_zh": "电信垂直模型 OTel-2.0 下载超 180 万；窄域决策模型将 ECE 从 0.188 降至 0.033；0.8B 底座+每题独立 LoRA 性价比惊人。",
            "falsifier_en": "Falsified if zero-shot hosted frontier APIs close the domain-specific calibration gap to <1% ECE without customer fine-tuning.",
            "falsifier_zh": "若零样本商用 API 无需领域微调即可在垂直业务达到 <1% ECE，则被证伪。"
        },
        {
            "id": "T12",
            "title_en": "Private-Only Leaderboards & Correlated-Error Reality Check",
            "title_zh": "全私有化评测基准与“集体犯错”相关性警示",
            "evidence": "Decision Index 0.4.1 zeroed out public benchmark weight (60% private same + 40% private new) due to rapid overfitting; DecisionReplay (2611.34627) found 72% of commercial models fail on the exact same wrong option.",
            "evidence_zh": "DI 0.4.1 因刷榜风险将公开集权重清零；DecisionReplay 警示 17 款商用模型在错题上有 72% 选择同一错误选项，简单投票集成收益受限。",
            "falsifier_en": "Falsified if genuinely diverse architectures (encoder + hybrid + diffusion + audio) cut inter-model error correlation below 30%.",
            "falsifier_zh": "若真正异构架构（编码器+混合+扩散）集成能将模型间错误相关性降至 30% 以下，则被证伪。"
        }
    ]

    # Awesome ecosystem summary + curated highlights from all 313 items
    ecosystem_sections = []
    for sec_name, items in aw.items():
        if items:
            ecosystem_sections.append({
                "section": sec_name,
                "count": len(items),
                "items": items
            })

    payload = {
        "meta": {
            "project": "Decision Prism",
            "subtitle_en": "Frontier Decision Models Observatory & Bilingual Field Guide",
            "subtitle_zh": "前沿决策模型（System One）全景观测站与双语技术图谱",
            "snapshot_date": "2026-12-04",
            "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "repo_url": "https://github.com/hyfine/decision-prism",
            "pages_url": "https://hyfine.github.io/decision-prism/",
            "stats": {
                "di_text_models": text_lb["total_models"],
                "di_vision_models": vision_lb["total_models"],
                "hosted_apis": len(hosted_apis),
                "deep_open_models": len(open_models),
                "papers_curated": len(papers),
                "awesome_total": sum(len(v) for v in aw.values()),
                "method_families": len(families),
                "top_text_score": text_lb["top_score"],
                "top_vision_score": vision_lb["top_score"],
                "top_aa_score": 76.4
            },
            "sources": {
                "decision_index": "https://huggingface.co/spaces/multimodalart/jev-decision-index (commit 979dc721e2, 2026-12-04)",
                "awesome_list": "https://github.com/AnotiaWang/awesome-decision-models (commit ab006606fa, 2026-12-04)",
                "aa_index": "https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index (v2.1, 2026-12-02)",
                "local_audit": "infra/decision_model/technical_docs + local Jeva, kev, laya, openjev-rlcd, semantic-router checkouts"
            }
        },
        "families": families,
        "hosted_apis": hosted_apis,
        "open_models": open_models,
        "inference_techniques": inference_techniques,
        "papers": papers,
        "timeline": timeline,
        "sota_trajectory": sota_trajectory,
        "aa_highlights": aa_highlights,
        "architecture_plates": architecture_plates,
        "trends": trends,
        "decision_index_text": text_lb,
        "decision_index_vision": vision_lb,
        "ecosystem_sections": ecosystem_sections
    }

    out_path = os.path.join(ROOT, "data", "prism_data.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"Wrote {out_path} ({os.path.getsize(out_path):,} bytes)")
    print("Stats:", json.dumps(payload["meta"]["stats"], indent=2))

if __name__ == "__main__":
    build_canonical()
