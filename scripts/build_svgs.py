#!/usr/bin/env python3
"""
Generate crisp, publication-grade standalone SVG visual plates for Decision Prism:
  1. assets/prism-mark.svg             - Geometric brand emblem
  2. assets/hero-prism.en.svg / .zh.svg - Animated Prism refraction diagram (State -> 1 Forward Pass -> Choice/Noul/Score/Null)
  3. assets/architecture-plates.svg    - 6-panel comparative Architecture Atlas (F1-F7)
  4. assets/workflow-flowchart.svg     - End-to-End Decision Inference + Training Flowchart
  5. assets/evolution-swimlanes.svg    - 5-Track Parallel Evolution Swimlanes (2024 - 2026.12)
  6. assets/family-tree.svg            - Orthogonal F1-F8 Method Family Tree
  7. assets/trajectory-pareto.svg      - SOTA Climb (Sep-Dec 2026) + Score vs Latency Pareto Frontier
"""
import html
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA_PATH = ROOT / "data" / "prism_data.json"

FONT = "system-ui,-apple-system,Segoe UI,Roboto,Helvetica Neue,PingFang SC,Noto Sans SC,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,monospace"


def write_svg(name: str, content: str):
    p = ASSETS / name
    p.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Wrote {p} ({len(content):,} bytes)")

def build_mark():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="Decision Prism Emblem">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <linearGradient id="prism" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#E0E7FF"/>
      <stop offset="50%" stop-color="#C7D2FE"/>
      <stop offset="100%" stop-color="#99F6E4"/>
    </linearGradient>
  </defs>
  <rect width="96" height="96" rx="22" fill="url(#bg)"/>
  <!-- Incoming state beam -->
  <line x1="10" y1="54" x2="36" y2="48" stroke="#F8FAFC" stroke-width="3.2" stroke-linecap="round"/>
  <!-- Refracted typed probability beams -->
  <line x1="56" y1="44" x2="86" y2="26" stroke="#818CF8" stroke-width="3" stroke-linecap="round"/>
  <line x1="58" y1="48" x2="86" y2="43" stroke="#34D399" stroke-width="3" stroke-linecap="round"/>
  <line x1="59" y1="52" x2="86" y2="60" stroke="#FBBF24" stroke-width="3" stroke-linecap="round"/>
  <line x1="56" y1="56" x2="86" y2="76" stroke="#FB7185" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="4 3"/>
  <!-- Glass Prism Triangle -->
  <polygon points="48,18 24,72 72,72" fill="url(#prism)" fill-opacity="0.18" stroke="#E2E8F0" stroke-width="2.6" stroke-linejoin="round"/>
  <polygon points="48,26 32,66 64,66" fill="none" stroke="#818CF8" stroke-opacity="0.55" stroke-width="1.2"/>
  <!-- End nodes -->
  <circle cx="86" cy="26" r="3" fill="#818CF8"/>
  <circle cx="86" cy="43" r="3" fill="#34D399"/>
  <circle cx="86" cy="60" r="3" fill="#FBBF24"/>
  <circle cx="86" cy="76" r="2.6" fill="#FB7185"/>
</svg>"""
    write_svg("prism-mark.svg", svg)

def build_hero(data, lang="en"):
    zh = (lang == "zh")
    snap = data["meta"]["snapshot_date"]
    t_kicker = "DECISION PRISM · 单次前向折射模型" if zh else "DECISION PRISM · SINGLE-PASS REFRACTION MODEL"
    t_in_h = "输入状态 State (x)" if zh else "Input State (x)"
    t_in_1 = "文本 / JSON / 图像 / 音频 / 视频" if zh else "Text · JSON · Image · Audio · Video"
    t_in_2 = "状态仅编码一次（零自回归解码）" if zh else "Encoded once · Zero autoregressive decode"
    t_prism = "决策棱镜" if zh else "DECISION PRISM"
    t_prism_sub = "单次前向 · 校准读出" if zh else "1 Forward Pass · Calibrated Readout"
    t_c = "CHOICE 类别分布" if zh else "CHOICE · Categorical"
    t_c_v = "Billing 0.84 · Tech 0.12 · Other 0.04"
    t_n = "NOUL 真值概率" if zh else "NOUL · Boolean Truth"
    t_n_v = "P(escalate = True) = 0.91"
    t_s = "SCORE 有序期望" if zh else "SCORE · Ordered Rubric"
    t_s_v = "E[urgency] = 1.76 / 2.0  (p=[.02,.20,.78])"
    t_u = "NULL 显式拒答" if zh else "NULL · Open-Set Abstention"
    t_u_v = "p_⊥ = 1 − ρ = 0.06  → 低于阈值转人工" if zh else "p_⊥ = 1 − ρ = 0.06 → Route to human if > τ"
    t_foot = f"输出 token = 0 · 主流 API 仅按输入计费 ($0.01–$0.24/M) · {snap} 观测快照" if zh else f"Output tokens = 0 · Input-only billing ($0.01–$0.24/M) · {snap} Observatory Snapshot"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 400" width="1120" height="400" role="img" aria-label="Decision Prism refraction diagram" font-family="{FONT}">
  <defs>
    <linearGradient id="hbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0B1120"/>
      <stop offset="55%" stop-color="#111C35"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <linearGradient id="pfill" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#818CF8" stop-opacity="0.30"/>
      <stop offset="55%" stop-color="#34D399" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#FBBF24" stop-opacity="0.22"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.85" fill="#94A3B8" opacity="0.18"/>
    </pattern>
    <style>
      .pulse {{ stroke-dasharray: 8 10; animation: flow 2.4s linear infinite; }}
      .pulse2 {{ stroke-dasharray: 6 12; animation: flow 1.9s linear infinite; }}
      @keyframes flow {{ from {{ stroke-dashoffset: 36; }} to {{ stroke-dashoffset: 0; }} }}
    </style>
  </defs>
  <rect width="1120" height="400" rx="18" fill="url(#hbg)"/>
  <rect width="1120" height="400" rx="18" fill="url(#grid)"/>

  <text x="32" y="34" fill="#94A3B8" font-size="11.5" font-weight="700" letter-spacing="1.6">{html.escape(t_kicker)}</text>

  <!-- Left Input State Card -->
  <rect x="32" y="112" width="276" height="168" rx="14" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
  <rect x="48" y="128" width="10" height="10" rx="5" fill="#38BDF8"/>
  <text x="66" y="137" fill="#F8FAFC" font-size="15" font-weight="700">{html.escape(t_in_h)}</text>
  <text x="48" y="164" fill="#CBD5E1" font-size="12">{html.escape(t_in_1)}</text>
  <rect x="48" y="178" width="244" height="58" rx="8" fill="#0F172A" stroke="#334155"/>
  <text x="58" y="198" fill="#94A3B8" font-family="{MONO}" font-size="10.5">"Charged twice on order #8419.</text>
  <text x="58" y="214" fill="#94A3B8" font-family="{MONO}" font-size="10.5"> Refund today or I cancel pro."</text>
  <text x="58" y="229" fill="#38BDF8" font-family="{MONO}" font-size="10">+ schema(choice, noul, score)</text>
  <text x="48" y="262" fill="#34D399" font-size="11.5" font-weight="600">{html.escape(t_in_2)}</text>

  <!-- Incoming Beam -->
  <line x1="308" y1="196" x2="438" y2="196" stroke="#E2E8F0" stroke-width="4" stroke-opacity="0.35"/>
  <line x1="308" y1="196" x2="438" y2="196" stroke="#38BDF8" stroke-width="3" class="pulse"/>

  <!-- Central Prism -->
  <polygon points="518,76 410,308 626,308" fill="url(#pfill)" stroke="#E2E8F0" stroke-width="2.4" stroke-linejoin="round"/>
  <polygon points="518,104 434,292 602,292" fill="none" stroke="#818CF8" stroke-opacity="0.45" stroke-width="1.2"/>
  <text x="518" y="216" text-anchor="middle" fill="#F8FAFC" font-size="14" font-weight="800" letter-spacing="1.2">{html.escape(t_prism)}</text>
  <text x="518" y="238" text-anchor="middle" fill="#CBD5E1" font-size="11">{html.escape(t_prism_sub)}</text>
  <text x="518" y="264" text-anchor="middle" fill="#94A3B8" font-family="{MONO}" font-size="10.5">p(k|x,q,C) = softmax(z/T)</text>

  <!-- Refracted Beams -->
  <path d="M562,164 C625,130 665,98 730,90" fill="none" stroke="#818CF8" stroke-width="3" stroke-opacity="0.38"/>
  <path d="M562,164 C625,130 665,98 730,90" fill="none" stroke="#818CF8" stroke-width="2.6" class="pulse2"/>

  <path d="M580,196 C640,185 675,172 730,170" fill="none" stroke="#34D399" stroke-width="3" stroke-opacity="0.38"/>
  <path d="M580,196 C640,185 675,172 730,170" fill="none" stroke="#34D399" stroke-width="2.6" class="pulse2"/>

  <path d="M594,230 C650,242 680,248 730,250" fill="none" stroke="#FBBF24" stroke-width="3" stroke-opacity="0.38"/>
  <path d="M594,230 C650,242 680,248 730,250" fill="none" stroke="#FBBF24" stroke-width="2.6" class="pulse2"/>

  <path d="M604,264 C655,295 685,322 730,328" fill="none" stroke="#FB7185" stroke-width="2.5" stroke-opacity="0.35"/>
  <path d="M604,264 C655,295 685,322 730,328" fill="none" stroke="#FB7185" stroke-width="2.2" class="pulse"/>

  <!-- Output Cards (4 Primitives) -->
  <!-- Choice -->
  <rect x="730" y="54" width="358" height="66" rx="11" fill="#1E293B" stroke="#818CF8" stroke-width="1.4"/>
  <text x="746" y="76" fill="#A5B4FC" font-size="11.5" font-weight="800" letter-spacing="0.8">{html.escape(t_c)}</text>
  <text x="746" y="96" fill="#F8FAFC" font-family="{MONO}" font-size="11">{html.escape(t_c_v)}</text>
  <rect x="746" y="104" width="240" height="6" rx="3" fill="#0F172A"/>
  <rect x="746" y="104" width="201" height="6" rx="3" fill="#818CF8"/>

  <!-- Noul -->
  <rect x="730" y="134" width="358" height="66" rx="11" fill="#1E293B" stroke="#34D399" stroke-width="1.4"/>
  <text x="746" y="156" fill="#6EE7B7" font-size="11.5" font-weight="800" letter-spacing="0.8">{html.escape(t_n)}</text>
  <text x="746" y="176" fill="#F8FAFC" font-family="{MONO}" font-size="11">{html.escape(t_n_v)}</text>
  <rect x="746" y="184" width="240" height="6" rx="3" fill="#0F172A"/>
  <rect x="746" y="184" width="218" height="6" rx="3" fill="#34D399"/>

  <!-- Score -->
  <rect x="730" y="214" width="358" height="66" rx="11" fill="#1E293B" stroke="#FBBF24" stroke-width="1.4"/>
  <text x="746" y="236" fill="#FDE68A" font-size="11.5" font-weight="800" letter-spacing="0.8">{html.escape(t_s)}</text>
  <text x="746" y="256" fill="#F8FAFC" font-family="{MONO}" font-size="11">{html.escape(t_s_v)}</text>
  <rect x="746" y="264" width="240" height="6" rx="3" fill="#0F172A"/>
  <rect x="746" y="264" width="211" height="6" rx="3" fill="#FBBF24"/>

  <!-- Null -->
  <rect x="730" y="294" width="358" height="62" rx="11" fill="#1E293B" stroke="#FB7185" stroke-width="1.4" stroke-dasharray="5 3"/>
  <text x="746" y="316" fill="#FDA4AF" font-size="11.5" font-weight="800" letter-spacing="0.8">{html.escape(t_u)}</text>
  <text x="746" y="338" fill="#F8FAFC" font-family="{MONO}" font-size="11">{html.escape(t_u_v)}</text>

  <!-- Footer -->
  <text x="32" y="382" fill="#94A3B8" font-size="11">{html.escape(t_foot)}</text>
</svg>"""
    write_svg(f"hero-prism.{lang}.svg", svg)

def build_architecture_atlas():
    panels = [
        ("01 · OPTION-TOKEN READOUT (F1)", "Decider-31B · Linne Oak · SemIf · SGLang", "#4338CA",
         ["State + Q + Options → Causal Backbone", "Last prompt token hidden h_last", "Slice W_LM[t_A, t_B, ...] → softmax(z/T(K))"],
         "Δ Zero arch surgery · Fast baseline · Slot bias risk"),
        ("02 · PARTIAL NON-CAUSAL + 255-CODE (F3+F4)", "vLLM-SR D3 · Perplexity v1.1–v1.3", "#0891B2",
         ["48 Causal Gated-DeltaNet + 16 Non-Causal Full-Attn", "Vision tower (27L) + 2 FPS video (32 frames)", "FP32 Fixed-Slot Head W_code ∈ R^(255×5120)"],
         "Δ Rich bidirectional option interaction · No cross-Q KV"),
        ("03 · SHARED-PREFIX TREE + POINTER (F3+F4)", "Kev 1.0 (0.8B–27B) · Strands · Flide", "#059669",
         ["Encode long State ONCE (up to 65K KV cache)", "Fork isolated causal branches per Question", "2.62M Pointer Head scores options + fitted T"],
         "Δ Amortizes long state · Zero cross-question leakage"),
        ("04 · INDEPENDENT OPTION MEMORY (F3)", "Jeva-4B (NUS · arXiv:2610.18773v2)", "#D97706",
         ["Encode State z_0 & each Option u_i independently", "1-layer 8-head cross-attn updates ONLY z_0→z_1", "Dot score + coverage gate ρ → p_⊥ = 1−ρ"],
         "Δ Exact permutation symmetry · 27.98× option K/V cache"),
        ("05 · BIDIRECTIONAL ENCODER (F2)", "Laya (421M/322M) · GLiNER2.5 · MediaPipe", "#7C3AED",
         ["Script Router → ModernBERT / mmBERT (100+ langs)", "Typed Q-embedding + 2-layer decision Transformer", "Marker scorer → ONNX / CoreML / ANE / CPU"],
         "Δ 5.8–33 ms on edge · Needs domain FT & recalibration"),
        ("06 · TWO-STAGE RLCD & SYSTEM 1.5 (F5+F7)", "OpenJev-RLCD · UniJev-CORA · Granite Switch · inkling-2", "#E11D48",
         ["Stage 1: Pathwise Brier calibration (or CORA bins)", "Stage 2: KL-anchored REINFORCE / Looped depth", "Conformal gate: Fast Sys-1 OR hot-swap CoT/aLoRA"],
         "Δ Blocks 81% prompt injection · Report escalation p95")
    ]
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 660" width="1160" height="660" role="img" aria-label="Six Decision Model Architectures" font-family="{FONT}">
  <rect width="1160" height="660" rx="16" fill="#FAF9F6" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="32" y="38" fill="#0F172A" font-size="18" font-weight="800">Six Canonical Decision Model Architectures · 六大代表架构对比</text>
  <text x="32" y="58" fill="#475569" font-size="12">Same /v1/systemone typed interface — radically different attention masks, readout heads, caching surfaces, and compute trade-offs.</text>"""]

    for idx, (title, sub, color, steps, delta) in enumerate(panels):
        col = idx % 3
        row = idx // 3
        x = 28 + col * 374
        y = 78 + row * 280
        parts.append(f"""
  <g transform="translate({x},{y})">
    <rect width="356" height="262" rx="13" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.4"/>
    <rect width="356" height="44" rx="13" fill="{color}"/>
    <rect y="30" width="356" height="14" fill="{color}"/>
    <text x="14" y="22" fill="#FFFFFF" font-size="11.5" font-weight="800" letter-spacing="0.4">{html.escape(title)}</text>
    <text x="14" y="38" fill="#E2E8F0" font-size="10.5">{html.escape(sub)}</text>""")
        for s_i, st in enumerate(steps):
            sy = 60 + s_i * 50
            parts.append(f"""
    <rect x="14" y="{sy}" width="328" height="36" rx="8" fill="#F8FAFC" stroke="#E2E8F0"/>
    <circle cx="28" cy="{sy+18}" r="4.5" fill="{color}"/>
    <text x="40" y="{sy+22}" fill="#1E293B" font-size="11">{html.escape(st)}</text>""")
            if s_i < 2:
                parts.append(f'<line x1="178" y1="{sy+36}" x2="178" y2="{sy+50}" stroke="{color}" stroke-width="1.6" stroke-dasharray="2 2"/>')
        parts.append(f"""
    <rect x="14" y="214" width="328" height="34" rx="8" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-opacity="0.35"/>
    <text x="24" y="235" fill="{color}" font-size="10.8" font-weight="700">{html.escape(delta)}</text>
  </g>""")
    parts.append("</svg>")
    write_svg("architecture-plates.svg", "\n".join(parts))

def build_workflow_flowchart():
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 510" width="1160" height="510" role="img" aria-label="End-to-End Decision Model Inference and Training Flowchart" font-family="{FONT}">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arrI" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4338CA"/>
    </marker>
    <marker id="arrE" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
    </marker>
  </defs>
  <rect width="1160" height="510" rx="16" fill="#FAF9F6" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="32" y="36" fill="#0F172A" font-size="18" font-weight="800">End-to-End Inference &amp; Training Flowchart · 推理与训练端到端流程图</text>
  <text x="32" y="56" fill="#475569" font-size="12">Top lane: Online Single-Pass Decision &amp; Selective Risk Control. Bottom lane: Offline Post-Training (SFT / CORA / Two-Stage RLCD / RLCDR).</text>

  <!-- TOP LANE: ONLINE INFERENCE -->
  <rect x="24" y="74" width="1112" height="202" rx="14" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="40" y="96" fill="#4338CA" font-size="11.5" font-weight="800" letter-spacing="1">ONLINE INFERENCE &amp; CONTROL PLANE · 在线推理与风险控制流水线</text>

  <!-- Box 1 -->
  <rect x="40" y="114" width="168" height="106" rx="10" fill="#EEF2FF" stroke="#818CF8" stroke-width="1.4"/>
  <text x="52" y="136" fill="#312E81" font-size="12" font-weight="800">1. Typed Request</text>
  <text x="52" y="155" fill="#334155" font-size="10.5">• State x (Text/Img/Vid)</text>
  <text x="52" y="172" fill="#334155" font-size="10.5">• M typed questions q</text>
  <text x="52" y="189" fill="#334155" font-size="10.5">• Legal options C_1..K</text>
  <text x="52" y="206" fill="#4338CA" font-size="10">Code filters permissions!</text>

  <line x1="208" y1="167" x2="236" y2="167" stroke="#4338CA" stroke-width="2" marker-end="url(#arrI)"/>

  <!-- Box 2 -->
  <rect x="240" y="114" width="192" height="106" rx="10" fill="#ECFEFF" stroke="#06B6D4" stroke-width="1.4"/>
  <text x="252" y="136" fill="#155E75" font-size="12" font-weight="800">2. Encoding &amp; Mask</text>
  <text x="252" y="155" fill="#334155" font-size="10.5">• Shared-Prefix Tree (Kev)</text>
  <text x="252" y="172" fill="#334155" font-size="10.5">• Partial Non-Causal (D3)</text>
  <text x="252" y="189" fill="#334155" font-size="10.5">• Indep. Option Cache (Jeva)</text>
  <text x="252" y="206" fill="#0E7490" font-size="10">• Shared-KV aLoRA (Granite)</text>

  <line x1="432" y1="167" x2="460" y2="167" stroke="#4338CA" stroke-width="2" marker-end="url(#arrI)"/>

  <!-- Box 3 -->
  <rect x="464" y="114" width="188" height="106" rx="10" fill="#ECFDF5" stroke="#10B981" stroke-width="1.4"/>
  <text x="476" y="136" fill="#065F46" font-size="12" font-weight="800">3. Probability Readout</text>
  <text x="476" y="155" fill="#334155" font-size="10.5">• Option-token logits (F1)</text>
  <text x="476" y="172" fill="#334155" font-size="10.5">• Pointer / 255-code (F3)</text>
  <text x="476" y="189" fill="#334155" font-size="10.5">• Coverage Null gate ρ</text>
  <text x="476" y="206" fill="#047857" font-size="10">0 generated text tokens</text>

  <line x1="652" y1="167" x2="680" y2="167" stroke="#4338CA" stroke-width="2" marker-end="url(#arrI)"/>

  <!-- Box 4 -->
  <rect x="684" y="114" width="186" height="106" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.4"/>
  <text x="696" y="136" fill="#92400E" font-size="12" font-weight="800">4. Calibration &amp; Debias</text>
  <text x="696" y="155" fill="#334155" font-size="10.5">• Per-K Temp T(K)</text>
  <text x="696" y="172" fill="#334155" font-size="10.5">• Optional 2-pass reverse</text>
  <text x="696" y="189" fill="#334155" font-size="10.5">• Prior / Clone invariance</text>
  <text x="696" y="206" fill="#B45309" font-size="10">Check subgroup ECE!</text>

  <line x1="870" y1="167" x2="898" y2="167" stroke="#4338CA" stroke-width="2" marker-end="url(#arrI)"/>

  <!-- Box 5: Decision Gate -->
  <rect x="902" y="106" width="218" height="154" rx="10" fill="#FFF1F2" stroke="#F43F5E" stroke-width="1.5"/>
  <text x="914" y="128" fill="#9F1239" font-size="12" font-weight="800">5. Conformal Action Gate</text>
  <rect x="914" y="138" width="194" height="32" rx="6" fill="#DCFCE7" stroke="#22C55E"/>
  <text x="922" y="158" fill="#166534" font-size="10.5" font-weight="700">max(p) ≥ τ → Auto-Execute</text>
  <rect x="914" y="177" width="194" height="32" rx="6" fill="#FEF3C7" stroke="#F59E0B"/>
  <text x="922" y="197" fill="#92400E" font-size="10.5" font-weight="700">τ_lo ≤ p &lt; τ → Sys-2 / CoT</text>
  <rect x="914" y="216" width="194" height="32" rx="6" fill="#FFE4E6" stroke="#F43F5E"/>
  <text x="922" y="236" fill="#9F1239" font-size="10.5" font-weight="700">p_⊥ &gt; τ_null → Abstain/Human</text>

  <text x="40" y="254" fill="#64748B" font-size="10.5">Observability: Log calibrated distributions, escalation rate, p95 tail latency &amp; drift via OpenInference decision.* spans.</text>

  <!-- BOTTOM LANE: OFFLINE TRAINING ROUTES -->
  <rect x="24" y="294" width="1112" height="196" rx="14" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="40" y="316" fill="#059669" font-size="11.5" font-weight="800" letter-spacing="1">OFFLINE POST-TRAINING &amp; CALIBRATION ROUTES · 离线后训练与校准路线</text>

  <!-- Route A -->
  <rect x="40" y="332" width="340" height="140" rx="10" fill="#F8FAFC" stroke="#94A3B8"/>
  <text x="54" y="354" fill="#0F172A" font-size="12" font-weight="800">Route A · Supervised Proper-Score + CORA</text>
  <text x="54" y="374" fill="#334155" font-size="10.5">1. Curate counterfactual pairs (Nimble) &amp; tasksource</text>
  <text x="54" y="392" fill="#334155" font-size="10.5">2. Train CE / Factorized Null+Choice CE (Jeva) / Brier</text>
  <text x="54" y="410" fill="#334155" font-size="10.5">3. Separate calibration via CORA bins (UniJev) or T(K)</text>
  <text x="54" y="432" fill="#059669" font-size="10.5" font-weight="700">✓ Stable across Text / Image / Video; zero RL collapse</text>
  <text x="54" y="452" fill="#64748B" font-size="10">Used by: Jeva-4B, UniJev, Kev 1.0, Nimble, Strands</text>

  <!-- Route B -->
  <rect x="404" y="332" width="352" height="140" rx="10" fill="#F8FAFC" stroke="#4338CA"/>
  <text x="418" y="354" fill="#312E81" font-size="12" font-weight="800">Route B · Two-Stage RLCD (OpenJev-RLCD)</text>
  <text x="418" y="374" fill="#334155" font-size="10.5">1. Sample M rationales r_1..M from current policy</text>
  <text x="418" y="392" fill="#334155" font-size="10.5">2. Stage 1: Pathwise Brier grad calibrates readout u(r)</text>
  <text x="418" y="410" fill="#334155" font-size="10.5">3. Stage 2: REINFORCE (sf=0.3, LOO, KL β=0.04 @ S1)</text>
  <text x="418" y="432" fill="#4338CA" font-size="10.5" font-weight="700">✓ GSM8K-Verify 81% Cov@5% vs GRPO 19%</text>
  <text x="418" y="452" fill="#64748B" font-size="10">Caveat: Generates rationales at test time; KL prevents collapse</text>

  <!-- Route C -->
  <rect x="780" y="332" width="340" height="140" rx="10" fill="#F8FAFC" stroke="#D97706"/>
  <text x="794" y="354" fill="#92400E" font-size="12" font-weight="800">Route C · Decision Models AS RL Rewards</text>
  <text x="794" y="374" fill="#334155" font-size="10.5">1. Calibrate 1-pass order-debiased judge (~100 labels)</text>
  <text x="794" y="392" fill="#334155" font-size="10.5">2. RLCDR: Reference-free RL reward on MATH (no key!)</text>
  <text x="794" y="410" fill="#334155" font-size="10.5">3. DM-PRM: Zero-shot step credit assignment for GRPO</text>
  <text x="794" y="432" fill="#B45309" font-size="10.5" font-weight="700">✓ +20 pts ALFWorld GRPO (1.5B policy); no reward hack</text>
  <text x="794" y="452" fill="#64748B" font-size="10">Papers: arXiv:2611.25135 (RLCDR) &amp; 2611.27068 (DM-PRM)</text>
</svg>"""
    write_svg("workflow-flowchart.svg", svg)

def build_swimlanes(data):
    st = data["meta"]["stats"]
    days = data["meta"]["days_elapsed"]
    snap = data["meta"]["snapshot_date"]
    lanes = [
        ("LANE 1 · HOSTED APIS", "商用托管 API", "#4338CA", [
            (0.16, "Sep 15", "Jev 1.13 ($0.042/M)"),
            (0.35, "Oct 1–9", "Clef · Pplx · Luna · MS-1"),
            (0.54, "Nov 11–17", "Gemini Dec-1 · MS-1.1 GA"),
            (0.75, "Dec 11–15", "Clef 2 · Gemini Dec-2 (78.6)"),
            (0.94, "Dec 16–21", "Jev 1.16 LTS · GLiDE v1.3 (79.1)")
        ]),
        ("LANE 2 · OPEN MODELS", "开源模型架构", "#0891B2", [
            (0.19, "Sep 18", "Laya · vLLM-SR D1/D2"),
            (0.38, "Oct 10–18", "D3 · Kev 1.0 · Jeva-4B"),
            (0.56, "Nov 12–25", "karpo · Granite · inkling-2"),
            (0.76, "Dec 11–15", "Clef 2 · Nemotron-3.5-8B"),
            (0.94, "Dec 19–21", "REAX 1.5 (62ms) · JDI 1.6 (0.99%)")
        ]),
        ("LANE 3 · ALGORITHMS & RL", "训练校准算法", "#059669", [
            (0.06, "1950–2024", "Brier · TempScale · GRPO"),
            (0.28, "Sep 30", "OpenJev-RLCD (2-stage)"),
            (0.51, "Oct 20–Nov 19", "CORA · LTT · GLiDE Loop"),
            (0.74, "Nov 20–Dec 10", "RLCDR · JevPTS · Decision Sink"),
            (0.94, "Dec 18–21", "Two-Speed Distill · PACT")
        ]),
        ("LANE 4 · RUNTIMES & SDKS", "推理引擎生态", "#D97706", [
            (0.22, "Sep", "vLLM-SR · Vercel GW"),
            (0.42, "Oct", "Ollama · llama.cpp · MLX"),
            (0.62, "Nov 9–25", "HF pipeline · SGLang"),
            (0.79, "Dec 7–14", "DeciderGraph · decision-cascade"),
            (0.95, "Dec 21", "Nace MCP Gate · S1Skills · JevOss")
        ]),
        ("LANE 5 · BENCHMARKS & AUDITS", "基准与安全审计", "#E11D48", [
            (0.25, "Sep 24–29", "JevAdv · Axiom · 346K Eval"),
            (0.45, "Oct 15", "DI 0.3.2 (166 models)"),
            (0.64, "Nov 9–29", "81% Inject · One Offset"),
            (0.80, "Dec 7–17", "37% Lenient · DECIDE Calls"),
            (0.95, "Dec 21", f"Slot-2 Bias · DI ({st['di_text_models']}T/{st['di_vision_models']}V)")
        ])
    ]
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 560" width="1160" height="560" role="img" aria-label="Five-Track Evolution Swimlanes" font-family="{FONT}">
  <rect width="1160" height="560" rx="16" fill="#0B1120"/>
  <text x="32" y="38" fill="#F8FAFC" font-size="18" font-weight="800">Five-Track Parallel Evolution Swimlanes · 五泳道并行演进图（1950 → {snap[:7]}）</text>
  <text x="32" y="58" fill="#94A3B8" font-size="12">How Hosted APIs, Open Weights, Calibration/RL Math, Production Runtimes, and Scientific Audits co-evolved across {days} explosive days.</text>"""]

    # Time axis markers
    x0, x1 = 215, 1110
    ticks = [(0.06, "Pre-2026"), (0.20, "Sep 2026"), (0.46, "Oct 2026"), (0.76, "Nov 2026"), (0.95, "Dec 2026")]
    for frac, lbl in ticks:
        tx = x0 + frac * (x1 - x0)
        parts.append(f'<line x1="{tx:.1f}" y1="74" x2="{tx:.1f}" y2="532" stroke="#1E293B" stroke-width="1.2" stroke-dasharray="4 4"/>')
        parts.append(f'<text x="{tx:.1f}" y="88" text-anchor="middle" fill="#64748B" font-size="10.5" font-weight="700">{lbl}</text>')

    for idx, (en_lbl, zh_lbl, color, nodes) in enumerate(lanes):
        y = 102 + idx * 86
        parts.append(f"""
  <rect x="24" y="{y}" width="1112" height="74" rx="11" fill="#111C35" stroke="#1E293B"/>
  <rect x="24" y="{y}" width="176" height="74" rx="11" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-opacity="0.5"/>
  <text x="36" y="{y+32}" fill="#F8FAFC" font-size="10.8" font-weight="800">{html.escape(en_lbl)}</text>
  <text x="36" y="{y+51}" fill="#CBD5E1" font-size="11">{html.escape(zh_lbl)}</text>
  <line x1="{x0}" y1="{y+37}" x2="{x1+16}" y2="{y+37}" stroke="{color}" stroke-opacity="0.45" stroke-width="2"/>""")
        for n_i, (frac, dt, txt) in enumerate(nodes):
            nx = x0 + frac * (x1 - x0)
            above = (n_i % 2 == 0)
            ty_dt = y + (16 if above else 64)
            ty_tx = y + (29 if above else 52)
            parts.append(f"""
  <circle cx="{nx:.1f}" cy="{y+37}" r="5.5" fill="{color}" stroke="#0B1120" stroke-width="2"/>
  <text x="{nx:.1f}" y="{ty_dt}" text-anchor="middle" fill="{color}" font-size="9.5" font-weight="700">{html.escape(dt)}</text>
  <text x="{nx:.1f}" y="{ty_tx}" text-anchor="middle" fill="#E2E8F0" font-size="9.8">{html.escape(txt)}</text>""")
    parts.append("</svg>")
    write_svg("evolution-swimlanes.svg", "\n".join(parts))

def build_family_tree():
    branches = [
        ("F1 · Option-Token Readout", "选项 Token 似然读出", "#4338CA", ["SemIf / LitJev", "karpo-31B / Seligo2", "JevRerank (2612.33328)", "SGLang /v1/decisions"]),
        ("F2 · Bidirectional Encoder", "双向编码动态标签", "#7C3AED", ["Nemotron-3.5-8B", "Laya / Gyra 421M", "TinyDecide 10M", "GLiNER2.5 / Phocinae"]),
        ("F3 · Pointer / Fixed / Option-Mem", "Pointer 与独立候选记忆", "#0891B2", ["Jeva-4B (Null+Cache)", "vLLM-SR D3 / GLiDE", "Cloudflare Clef 2", "Kev 1.0 / Strands"]),
        ("F4 · Attention Mask Surgery", "树前缀与局部非因果", "#059669", ["D3 / GLiDE Non-Causal", "BridgeJEV (0.21% flip)", "LightDecision-1 (MIT)", "Tree-Attn (2611.31174)"]),
        ("F5 · Proper-Score / RLCD / CORA", "适当评分与双速蒸馏", "#D97706", ["Two-Speed (2612.31084)", "OpenJev-RLCD / GS1", "UniJev (CORA) / PACT", "RLCDR & DM-PRM"]),
        ("F6 · Calibration & Ensembles", "后置校准与集成去偏", "#EA580C", ["Duumvir / REAX 1.5", "Decision Sink (2612.16699)", "Learn-then-Test (LTT)", "2-Order Avg (2612.34397)"]),
        ("F7 · Adaptive / System 1.5", "预填充扩展与分级升级", "#E11D48", ["JevPTS (2612.15110)", "GLiDE 24L Loop", "inkling-2 (Looped+CRC)", "Jeeves / Wald-4B"]),
        ("F8 · Omni-Modal & Control Plane", "全模态与万级技能控制面", "#0F766E", ["Gemini Dec-2 / SubQ 1.3", "JDI 1.6 (0.99% ECE)", "S1Skills (31×) / MCP", "DeciderGraph (9–170×)"])
    ]
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 620" width="1160" height="620" role="img" aria-label="Decision Model Method Family Tree" font-family="{FONT}">
  <rect width="1160" height="620" rx="16" fill="#FAF9F6" stroke="#E2E8F0" stroke-width="1.5"/>
  <text x="32" y="36" fill="#0F172A" font-size="18" font-weight="800">Frontier Decision Models · Orthogonal Method Family Tree (F1–F8) · 技术家族树</text>
  <text x="32" y="56" fill="#475569" font-size="12">One typed interface branches along three orthogonal axes: Readout Geometry × Learning Signal × Execution / Control Topology.</text>

  <!-- Root Node -->
  <rect x="28" y="256" width="210" height="106" rx="14" fill="#0F172A"/>
  <text x="133" y="290" text-anchor="middle" fill="#38BDF8" font-size="10.5" font-weight="800" letter-spacing="1.2">ROOT INTERFACE</text>
  <text x="133" y="313" text-anchor="middle" fill="#FFFFFF" font-size="14" font-weight="800">Typed Decision</text>
  <text x="133" y="332" text-anchor="middle" fill="#FFFFFF" font-size="14" font-weight="800">Models (System 1)</text>
  <text x="133" y="351" text-anchor="middle" fill="#94A3B8" font-family="{MONO}" font-size="10">p(k|x,q,C) · Choice/Noul/Score</text>"""]

    for i, (en, zh, color, leaves) in enumerate(branches):
        y = 78 + i * 65
        cy = y + 26
        parts.append(f"""
  <path d="M238,309 C282,309 282,{cy} 326,{cy}" fill="none" stroke="{color}" stroke-width="2" stroke-opacity="0.75"/>
  <rect x="326" y="{y}" width="270" height="52" rx="10" fill="#FFFFFF" stroke="{color}" stroke-width="1.6"/>
  <rect x="326" y="{y}" width="8" height="52" rx="4" fill="{color}"/>
  <text x="344" y="{y+22}" fill="#0F172A" font-size="11.5" font-weight="800">{html.escape(en)}</text>
  <text x="344" y="{y+40}" fill="#475569" font-size="10.8">{html.escape(zh)}</text>
  <line x1="596" y1="{cy}" x2="628" y2="{cy}" stroke="{color}" stroke-width="1.6"/>""")
        for j, lf in enumerate(leaves):
            lx = 628 + j * 128
            parts.append(f"""
  <rect x="{lx}" y="{y+8}" width="120" height="36" rx="8" fill="{color}" fill-opacity="0.09" stroke="{color}" stroke-opacity="0.35"/>
  <text x="{lx+60}" y="{y+30}" text-anchor="middle" fill="#1E293B" font-size="9.6" font-weight="600">{html.escape(lf)}</text>""")

    parts.append("</svg>")
    write_svg("family-tree.svg", "\n".join(parts))

def compute_pareto_frontier(rows):
    """Compute true mathematical upper-left Score vs Median-Latency Pareto envelope."""
    valid = [r for r in rows if r.get("median_ms") and r.get("full_score") is not None and not r.get("is_reference")]
    valid.sort(key=lambda r: (r["median_ms"], -r["full_score"]))
    frontier = []
    best_score = -1e9
    for r in valid:
        if r["full_score"] > best_score:
            frontier.append(r)
            best_score = r["full_score"]
    return frontier


def build_trajectory_pareto(data):
    sota = data["sota_trajectory"]
    meta = data["meta"]
    days = meta["days_elapsed"]
    delta = meta["sota_delta_pts"]
    snap = meta["snapshot_date"]
    top_model = meta["stats"]["top_text_model"]
    all_rows = data["decision_index_text"]["rows"]
    jev = data["decision_index_text"]["jev_reference"]

    # Always include live Pareto frontier + top 2 + canonical latency anchors + live Jev reference
    pareto_rows = compute_pareto_frontier(all_rows)
    anchor_names = [
        "Duumvir Decider (31B)", "REAX 1.5", "karpo-decision-31B", "GLiDE 27B",
        "Seligo2-31B", "Strands Decider v2 31B", "vLLM-SR d3-ultra (Decision 3.0, 27B)",
        "Kev 27B", "Nemotron-3.5-Decision-8B", "H2O Lightning E4B v1.0.1",
        "vLLM-SR d3-edge (0.6B)", "Laya"
    ]
    by_name = {r["name"]: r for r in all_rows}
    picks = []
    seen_eng = set()
    for candidate in [*all_rows[:2], *pareto_rows, *(by_name[w] for w in anchor_names if w in by_name)]:
        eng = candidate.get("engine")
        if eng not in seen_eng and candidate.get("median_ms") and candidate.get("full_score") is not None:
            seen_eng.add(eng)
            picks.append(candidate)
    if jev.get("median_ms") and jev.get("full_score") is not None:
        picks.append(jev)

    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 490" width="1160" height="490" role="img" aria-label="SOTA Trajectory and Score vs Latency Pareto Frontier" font-family="{FONT}">
  <rect width="1160" height="490" rx="16" fill="#0B1120"/>
  <text x="32" y="36" fill="#F8FAFC" font-size="18" font-weight="800">Frontier Trajectory &amp; Score–Latency Pareto · 前沿演进轨迹与精度-延迟帕累托前沿</text>
  <text x="32" y="56" fill="#94A3B8" font-size="12">Left: {days}-day SOTA climb (+{delta:.2f} pts peak; active #1 {html.escape(top_model)}). Right: DI 0.4.1 ({meta['stats']['di_text_models']}-model pool) live Pareto frontier vs {html.escape(jev['name'])}.</text>

  <!-- LEFT CHART: SOTA CLIMB -->
  <rect x="28" y="76" width="528" height="390" rx="13" fill="#111C35" stroke="#1E293B"/>
  <text x="48" y="102" fill="#E2E8F0" font-size="13" font-weight="800">A. SOTA Climb (Sep 15 → {snap})</text>"""]

    # Grid Y: 58 to 78
    lx0, lx1, ly0, ly1 = 82, 524, 412, 128
    for val in [60, 65, 70, 75]:
        py = ly0 - (val - 58) / (78 - 58) * (ly0 - ly1)
        parts.append(f'<line x1="{lx0}" y1="{py:.1f}" x2="{lx1}" y2="{py:.1f}" stroke="#1E293B" stroke-dasharray="3 3"/>')
        parts.append(f'<text x="{lx0-10}" y="{py+4:.1f}" text-anchor="end" fill="#64748B" font-size="10">{val}</text>')

    pts = []
    for i, item in enumerate(sota):
        px = lx0 + i / (len(sota) - 1) * (lx1 - lx0)
        py = ly0 - (item["score"] - 58) / (78 - 58) * (ly0 - ly1)
        pts.append((px, py, item))
    path_d = " ".join(f"{'M' if i==0 else 'L'}{p[0]:.1f},{p[1]:.1f}" for i, p in enumerate(pts))
    area_d = path_d + f" L{pts[-1][0]:.1f},{ly0} L{pts[0][0]:.1f},{ly0} Z"
    parts.append(f'<path d="{area_d}" fill="#818CF8" fill-opacity="0.14"/>')
    parts.append(f'<path d="{path_d}" fill="none" stroke="#818CF8" stroke-width="2.8"/>')

    for i, (px, py, item) in enumerate(pts):
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#34D399" stroke="#0B1120" stroke-width="2"/>')
        dy = -12 if i % 2 == 0 else 18
        short_lbl = item["label"].replace("vLLM-SR ", "").replace(" (Ensemble)", "")
        parts.append(f'<text x="{px:.1f}" y="{py+dy:.1f}" text-anchor="middle" fill="#F8FAFC" font-size="9.5" font-weight="700">{item["score"]:.2f}</text>')
        parts.append(f'<text x="{px:.1f}" y="{ly0+18}" text-anchor="middle" fill="#94A3B8" font-size="8.5">{item["date"][5:]}</text>')
        if i in (0, 2, 4, 5, 6):
            parts.append(f'<text x="{px:.1f}" y="{py+(dy-11 if dy<0 else dy+11):.1f}" text-anchor="middle" fill="#A5B4FC" font-size="8.8">{html.escape(short_lbl)}</text>')

    # RIGHT CHART: PARETO SCATTER (log10 ms: 5ms to 300ms vs Score 5 to 78)
    parts.append("""
  <rect x="574" y="76" width="558" height="390" rx="13" fill="#111C35" stroke="#1E293B"/>
  <text x="594" y="102" fill="#E2E8F0" font-size="13" font-weight="800">B. Full Score vs Median Latency (ms, log scale)</text>
  <circle cx="910" cy="98" r="4.5" fill="#34D399"/><text x="920" y="102" fill="#94A3B8" font-size="9.5">ECE ≤ 3%</text>
  <circle cx="980" cy="98" r="4.5" fill="#FBBF24"/><text x="990" y="102" fill="#94A3B8" font-size="9.5">3–7%</text>
  <circle cx="1040" cy="98" r="4.5" fill="#FB7185"/><text x="1050" y="102" fill="#94A3B8" font-size="9.5">&gt;7% / Ref</text>""")

    rx0, rx1, ry0, ry1 = 626, 1102, 412, 128
    for val in [10, 25, 40, 55, 70]:
        py = ry0 - (val - 5) / (78 - 5) * (ry0 - ry1)
        parts.append(f'<line x1="{rx0}" y1="{py:.1f}" x2="{rx1}" y2="{py:.1f}" stroke="#1E293B" stroke-dasharray="3 3"/>')
        parts.append(f'<text x="{rx0-10}" y="{py+4:.1f}" text-anchor="end" fill="#64748B" font-size="10">{val}</text>')
    for ms in [5, 10, 25, 50, 100, 200]:
        px = rx0 + (math.log10(ms) - math.log10(4.5)) / (math.log10(260) - math.log10(4.5)) * (rx1 - rx0)
        parts.append(f'<line x1="{px:.1f}" y1="{ry1}" x2="{px:.1f}" y2="{ry0}" stroke="#1E293B" stroke-dasharray="3 3"/>')
        parts.append(f'<text x="{px:.1f}" y="{ry0+18}" text-anchor="middle" fill="#64748B" font-size="9.5">{ms}ms</text>')

    # Live mathematically computed Pareto frontier polyline
    p_coords = []
    for m in pareto_rows:
        if 4.5 <= m["median_ms"] <= 260:
            px = rx0 + (math.log10(m["median_ms"]) - math.log10(4.5)) / (math.log10(260) - math.log10(4.5)) * (rx1 - rx0)
            py = ry0 - (m["full_score"] - 5) / (78 - 5) * (ry0 - ry1)
            p_coords.append((px, py))
    if p_coords:
        pd = " ".join(f"{'M' if i==0 else 'L'}{c[0]:.1f},{c[1]:.1f}" for i, c in enumerate(p_coords))
        parts.append(f'<path d="{pd}" fill="none" stroke="#38BDF8" stroke-width="1.8" stroke-dasharray="5 4" stroke-opacity="0.80"/>')

    offsets = {
        "Duumvir Decider (31B)": (0, -10),
        "REAX 1.5": (-6, -11),
        "karpo-decision-31B": (24, -4),
        "GLiDE 27B": (14, 13),
        "Seligo2-31B": (-22, 13),
        "vLLM-SR d3-ultra (Decision 3.0, 27B)": (16, 13),
        "Kev 27B": (-10, 14),
        "Nemotron-3.5-Decision-8B": (12, -10),
        "H2O Lightning E4B v1.0.1": (16, 13),
        "vLLM-SR d3-edge (0.6B)": (10, -10),
        "Laya": (18, -8),
        jev["name"]: (-4, 15)
    }
    label_set = {
        all_rows[0]["name"], all_rows[1]["name"], jev["name"],
        "karpo-decision-31B", "Seligo2-31B", "Nemotron-3.5-Decision-8B",
        "Kev 27B", "H2O Lightning E4B v1.0.1", "vLLM-SR d3-edge (0.6B)",
        "Laya", "vLLM-SR d3-ultra (Decision 3.0, 27B)"
    }
    for m in picks:
        ms = m["median_ms"]
        sc = m["full_score"]
        if not (4.5 <= ms <= 260):
            continue
        ece = m.get("ece_pct")
        px = rx0 + (math.log10(ms) - math.log10(4.5)) / (math.log10(260) - math.log10(4.5)) * (rx1 - rx0)
        py = ry0 - (sc - 5) / (78 - 5) * (ry0 - ry1)
        if m.get("is_reference"):
            col = "#FB7185"
            r = 6
        elif ece is not None and ece <= 3.0:
            col = "#34D399"
            r = 5.5
        elif ece is not None and ece <= 7.0:
            col = "#FBBF24"
            r = 5
        else:
            col = "#FB7185"
            r = 5
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{col}" stroke="#0B1120" stroke-width="1.6"/>')
        dx, dy = offsets.get(m["name"], (0, -9))
        short = (
            m["name"]
            .replace("vLLM-SR ", "")
            .replace(" (Decision 3.0, 27B)", "")
            .replace(" (NVFP4)", "")
            .replace(" v1.0.1", "")
            .replace(" (31B)", "")
            .replace(" (27B)", "")
            .replace(" (9B)", "")
            .replace(" (0.6B)", "")
            .replace("Nemotron-3.5-Decision-8B", "Nemotron-3.5-8B")
        )
        if m["name"] in label_set:
            parts.append(f'<text x="{px+dx:.1f}" y="{py+dy:.1f}" text-anchor="middle" fill="#E2E8F0" font-size="8.8" font-weight="600">{html.escape(short)}</text>')

    parts.append("</svg>")
    write_svg("trajectory-pareto.svg", "\n".join(parts))

def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    build_mark()
    build_hero(data, "en")
    build_hero(data, "zh")
    build_architecture_atlas()
    build_workflow_flowchart()
    build_swimlanes(data)
    build_family_tree()
    build_trajectory_pareto(data)

if __name__ == "__main__":
    main()
