# 前沿决策模型 · 深度技术指南（简体中文）

> **数据快照：** 2026-12-22 · [English Guide](guide.en.md) · [打开在线交互观测站 ↗](https://hyfine.github.io/decision-prism/#zh)

## 1. 统一数学接口与原语语义

给定输入状态 $x$（文本、JSON、图像、音频、视频或 PDF）、类型化问题 $q$ 及合法候选集合 $C = \{c_1, \dots, c_K\}$，**闭集决策模型**在无需自回归逐 token 解码的前提下，直接输出单纯形上的概率分布：

$$
p_\theta(k \mid x, q, C) \ge 0, \qquad \sum_{k=1}^K p_\theta(k \mid x, q, C) = 1.
$$

- **Choice（互斥多选）**：在 $K$ 个互斥候选上输出类别分布。
- **Noul（二元命题，OpenAI 称 `predicate`）**：命题为真的概率 $p(\mathrm{true} \mid x, q) \in (0, 1)$。注意：**Noul 不等于 Null**。
- **Score（有序量表）**：在有序等级 $\{v_1 < \dots < v_K\}$ 上输出分布，期望分 $\hat{s} = \sum_{k=1}^K v_k p_k$ 由概率分布加权得到，而非额外训练的连续回归头。
- **开集 Null 覆盖门（Jeva，[arXiv:2610.18773v2](https://arxiv.org/abs/2610.18773v2)）**：显式将“存在可接受候选的概率” $\rho$ 与“候选内部相对偏好” $q_k$ 分解：

$$
p_\perp = 1 - \rho, \qquad p_k = \rho \, q_k, \qquad p_\perp + \sum_{k=1}^K p_k = 1.
$$

### 两条必须牢记的边界
1. **Schema 零报错 ≠ 决策零错误**：有限输出空间只禁止吐出候选外字符串，绝不阻止模型“极其自信地选错”。[arXiv:2609.26758](https://arxiv.org/abs/2609.26758) 证明仅将选项名从 `0/1` 改为 `yes/no`，在 0% 格式错误率下即可引发高达 **70.4 个百分点**的翻转。
2. **单题答对 ≠ 概率校准**：校准的定义是统计群体的经验频率对齐——在模型声称约 80% 置信度的一批预测中，实际正确率也应约为 80%。

---

## 2. 四大核心读出几何结构

1. **选项 Token 与文本似然读出（`F1`）**：
   $$z_k = W_{\mathrm{LM}}[t_k]^\top h_{\mathrm{last}}, \qquad p_k = \mathrm{softmax}_k(z / T).$$
   零结构改动，是评测任何微调模型时的必备公平基线（SemIf、LitJev、SGLang `/v1/decisions`）。主要弱点是字母先验与位置偏置。
2. **动态 Pointer / 联合 Schema 打分头（`F3`）**：
   $$z_k = \frac{(W_Q h_{\mathrm{decide}})^\top (W_K h_{c_k})}{\sqrt{d}}.$$
   头参数量与词表解耦，支持动态变化候选数（Kev `2.62M`、Strands Decider `~1M`、Cloudflare Clef 联合 Schema 头）。
3. **局部非因果混合骨干 + 255 槽位 FP32 固定码表头（`F3 + F4`，vLLM-SR D3 / Perplexity）**：
   $$z = W_{\mathrm{code}} h_{\mathrm{last}}, \quad W_{\mathrm{code}} \in \mathbb{R}^{255 \times 5120}.$$
   本地源码实证（E1）：[vLLM-SR D3](https://huggingface.co/vllm-sr/d3)（`Qwen3.8-27B`，48 层因果 Gated DeltaNet + 16 层非因果 full-attention）仅在 16 层 full-attention 解除因果掩码，并将 `1.31M` 读出矩阵锁定为 FP32。代价是 state 高层表示会受问题影响，因此每个问题需作为独立序列按批前向，无法直接复用跨问题 KV 前缀。
4. **独立候选记忆 + 仅更新状态的决策栈（`F3`，Jeva-4B）**：
   $$z_0 = P_x E_\theta(x, \iota), \quad u_i = \mathrm{nrm}(P_o E_\theta(c_i)), \quad z_L = \mathrm{DecisionStack}(z_0, \{u_i\}), \quad s_i = z_L^\top u_i.$$
   请求状态与各候选分别独立编码，再通过 1 层 8 头 SwiGLU 决策栈（本地 CPU 精确计数 `13,370,117` 参数）仅更新请求向量 $z_0 \to z_L$。从结构上严格保证置换等变性、任意 $K$ 扩展、显式 Null 覆盖门 $\rho = \sigma((\max_i s_i - b)/\tau_{\mathrm{cov}})$，并支持跨请求复用候选 K/V 缓存（热缓存加速 **27.98×**）。

---

## 3. 训练与校准路线：Brier、OpenJev-RLCD、CORA、RLCDR 与 DM-PRM

### Brier 评分的严格适当性
$$L_{\mathrm{Brier}}(p, y) = \sum_{k=1}^K (p_k - y_k)^2, \qquad R_{\mathrm{Brier}} = 1 - L_{\mathrm{Brier}}.$$
当真实条件分布为 $q$ 时，期望 Brier 误差等于 $\sum_k(p_k - q_k)^2 + \sum_k q_k(1-q_k)$，仅在 $p = q$ 处取得唯一全局极小值。

### 两阶段“先校准后强化”（[OpenJev-RLCD](https://arxiv.org/abs/2609.38850)）
1. **阶段一（校准读出）**：模型为每道题采样 $M$ 条在策略推理链，在 `Answer:` 处读取候选分布 $u(r)$，仅沿路径梯度反向传播优化严格适当评分（同时更新骨干与读出）。
2. **阶段二（强化推理）**：从阶段一权重出发，叠加带留一基线（LOO）与 KL 锚点（$\beta=0.04$ 锚定阶段一）的 REINFORCE（`sf_coef=0.3`）。
- **Qwen3-1.7B 实证**：`GSM8K-Verify` 准确率 92.2% / Brier 0.135 / **5%风险覆盖率 81%**（GRPO 仅 19%）；`MMLU-Pro` 47.7% / **20%风险覆盖率 28%**（GRPO 为 0%）。
- **关键边界**：OpenJev-RLCD 部署时仍需生成推理文字，**不是**无文本解码版 Jev；且若撤掉 KL 锚点，单轨迹 RL 会学会直接关闭推理过程。

### 2026 年 10–12 月算法新突破
- **UniJev 与 CORA（[arXiv:2610.25784](https://arxiv.org/abs/2610.25784)）**：横评 5 种 RLCD 变体在文本/图像/视频上的表现，发现 4 种反而恶化了视觉 ECE；提出无需 RL 的分箱可靠度对齐算法 **CORA**，在保持准确率的同时显著压低多模态 ECE。
- **RLCDR（[arXiv:2611.25135](https://arxiv.org/abs/2611.25135)）与 DM-PRM（[arXiv:2611.27068](https://arxiv.org/abs/2611.27068)）**：反转范式——将校准后的单次前向决策判官用作无参考 RL 奖励（在 MATH 上媲美真值答案训练且无奖励作弊）和零样本过程奖励模型（1.5B 策略在 ALFWorld GRPO 上暴涨 **+20 分**）。
- **预填充时扩展（`JevPTS`，[arXiv:2612.15110](https://arxiv.org/abs/2612.15110)）与 Decision Sink（[arXiv:2612.16699](https://arxiv.org/abs/2612.16699)）**：在单次前向中重复完整 `(state, question, options)` 预填充可在**零输出 token** 下提升 29/32 项基准分；添加单个证据无关的 Decision Sink 选项可将证据不足时的高置信错答率从 **33–39% 压至 2–4%**。
- **有限样本风险保障（`Learn-then-Test`，[arXiv:2610.36311](https://arxiv.org/abs/2610.36311)）与共享底座安全（[arXiv:2612.11370](https://arxiv.org/abs/2612.11370)）**：点估计置信阈值在 147/190 项评测中违约而 Learn-then-Test 全部达标；与主力对话 LLM 共享底座的决策模型会被利用为廉价越狱与蒸馏代理。
- **双速自蒸馏（[arXiv:2612.31084](https://arxiv.org/abs/2612.31084)）、2 号槽偏置（[arXiv:2612.34397](https://arxiv.org/abs/2612.34397)）与动作级水印（`PACT`，[arXiv:2612.34308](https://arxiv.org/abs/2612.34308)）**：单一模型可将自身推理边缘分布自蒸馏为校准单次前向模式；判官审计揭示传统首尾检验漏检的 2 号槽偏好（约 1/5 样本翻转，双序平均可缓解）；`PACT` 首次实现仅凭下游应用动作检验决策模型版权归属。

---

## 4. 工程选型与必做上线验收矩阵

| 业务场景 | 优先候选路线 | 上线前强制验证项 |
|---|---|---|
| **CPU / 端侧 / 单片机（<35 ms）** | Laya / Gyra（`421M`）、MediaPipe Decision Maker、`d3-edge`（`0.6B`）、`Kev-0.8B`、`TinyDecide`（`10M`，8 MB ESP32-S3） | 领域微调、跨顺序一致性测试（警惕 Laya 零样本 28% 稳定性）、本地重校准 |
| **自托管高精度文本（GPU）** | `karpo-decision-31B`（94 ms）、`Kestrel 27B v1`（`1.77%` ECE）、`Strands Decider v2 31B`、`vLLM-SR d3-ultra`、`Nemotron-3.5-Decision-8B`（**18.3 ms** NVFP4） | 同基座免训练读出对照、分群 ECE（**Nemotron-3.5 必须本地重校准**）、NVFP4/FP8 概率漂移、并发 p95 尾延迟 |
| **多模态（图 / 视频 / 音频 / PDF）** | `Gemini Decision 2`（AA 并列第一 **79**，120–170 ms，五模态）、`Cloudflare Clef 2`（≤32 图）、`Microsoft-Decision-1.1`（≤8 图）、`Piccolo 27B VL`、`Decibel-30B` 与 `Dialog-DCN-1`（实时通话音频） | 图像前置/后置翻转检测（[2611.28535](https://arxiv.org/abs/2611.28535)）、视觉可加性检验（[2611.30096](https://arxiv.org/abs/2611.30096)）、公私分差审查 |
| **大候选库复用 + 允许无答案（开集）** | `Jeva-4B`（独立候选 K/V 缓存 + Null 门）、`LightDecision-1`（MIT）、`Decibel-30B`（128 候选）、`Decision Sink`（[2612.16699](https://arxiv.org/abs/2612.16699)） | 冷/热缓存分离延迟、Null AUROC 工作点、同义克隆与多标签概率堆积压测（[2610.29217](https://arxiv.org/abs/2610.29217)） |
| **高后果智能体安全门控** | **System 1.5**：高速 System-1 + `Learn-then-Test` 门控 $\tau$ + 短 CoT 升级（`Granite Switch aLoRA`、`inkling-2`、`DeciderGraph`）+ **确定性权限沙箱** | 两样本提示注入测试（[2611.27679](https://arxiv.org/abs/2611.27679)）、共享底座代理攻击评估（[2612.11370](https://arxiv.org/abs/2612.11370)）、Provenance Gate |
| **企业商用托管 API** | `Perplexity`（$0.01–$0.02/M）、`Jev 1.14` / `MS-Decision-1.1` / `Liquid d1.3-ultra`（$0.042/M）、`Gemini Decision 2` / `OpenAI Luna`（$0.10/M） | 锁定具体版本、适配 `noul` vs `predicate`、判官场景提供参考答案防 37% 宽容偏差（[2612.12159](https://arxiv.org/abs/2612.12159)） |

推荐最小验收矩阵：**准确率 × Brier/NLL × 分群 ECE × 风险-覆盖率曲线 × 顺序/克隆不变性 × 提示注入对抗 × p95/p99 尾延迟 × 真实 TCO**。
