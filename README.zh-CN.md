<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism 徽标"></a>
</p>

<h1 align="center">Decision Prism · 前沿决策模型全景观测站</h1>
<p align="center"><strong>一次状态输入，折射出校准概率分布，零 Token 文本生成。</strong></p>
<p align="center"><em>中英双语、证据分级的前沿决策模型（System One Models）技术图谱：涵盖六大架构、RLCD/CORA/RLCDR 算法、Decision Index 0.4.1 文本/视觉榜、36 篇奠基与前沿论文、313 项全量生态及 2026–2027 可证伪趋势。</em></p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img alt="在线交互观测站" src="https://img.shields.io/badge/在线交互观测站-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="中文 Excel 汇总表" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_工作表)-0891B2?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="English Excel" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="快照日期" src="https://img.shields.io/badge/数据快照-2026--12--04-0F172A?style=for-the-badge"></a>
</p>

[![Decision Prism 单次前向折射原理图：状态 + 类型化 Schema -> Choice / Noul / Score / Null 校准概率分布](assets/hero-prism.zh.svg)](https://hyfine.github.io/decision-prism/#zh)

---

## 为什么构建 Decision Prism？

自 2026 年 9 月 15 日 TypeSafe AI 发布 [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) 以来，**决策模型（Decision Models / System One Models）** 在短短 80 天内从单一创业 API 演化为席卷整个 AI 基础设施的控制面——OpenAI、Google、Microsoft、Perplexity、Cloudflare、Liquid AI、IBM、NVIDIA、vLLM Semantic Router、SGLang、Ollama、llama.cpp 与 Hugging Face（`transformers.pipeline("decision")`）已全面入局。

与此同时，行业叙事中混杂着大量容易误导工程决策的迷思：“Schema 零报错 = 零幻觉”、“换 Brier Loss = 复现 RLCD”、“单次前向 = 安全无风险”、“总榜高分 = 生产已校准”。**Decision Prism** 通过严格的 **E1–E3 / H / U 证据分级**，提供以下四大核心交付：

| 模块 | 核心内容 | 直达入口 |
|---|---|---|
| **在线交互观测站** | 动态棱镜实验台（实时调节温度 $T$、门控阈值 $\tau$、Jeva 开集 Null 门 $\rho$）、日夜主题 + 中英一键切换、363 模型可检索榜单与 313 项生态浏览 | [**打开在线交互页 ↗**](https://hyfine.github.io/decision-prism/#zh) |
| **中英双版 Excel 汇总表** | 含 12 个公式驱动工作表：动态总览看板、F1–F8 分类、DI 0.4.1 文本榜、Vision 0.4 视觉榜、14 家商用 API、30 款开源模型深度剖析、12 项免训练技术、36 篇论文、313 项全量生态、时间线与 12 条趋势 | [**中文汇总表 (.xlsx)**](data/Decision_Prism_Landscape_ZH.xlsx) · [**English (.xlsx)**](data/Decision_Prism_Landscape_EN.xlsx) |
| **深度技术指南** | 统一数学接口、Brier 严格适当性证明、OpenJev-RLCD 两阶段梯度、Jeva 独立候选记忆与缓存边界、D3/Kev/Laya 源码级对比及业务选型矩阵 | [**中文技术指南**](docs/guide.zh-CN.md) · [**English Guide**](docs/guide.en.md) |
| **2026 → 2027 趋势研判** | 12 条锚定 2026 年 11–12 月最新论文（`RLCDR`、`DM-PRM`、`One Offset`、`Too Fast to Doubt?`、`System 1.5`）的趋势判断，每条附带明确证伪条件 | [**中文趋势分析**](docs/trends-2026-2027.zh-CN.md) · [**English Trends**](docs/trends-2026-2027.en.md) |

---

## 1. 核心架构图、流程图、家族树、泳道图与时间轨迹图

### 六大代表架构横向对比（同一 `/v1/systemone` 接口下的迥异网络）

[![六大代表决策模型架构对照](assets/architecture-plates.svg)](https://hyfine.github.io/decision-prism/#architectures)

### 端到端在线推理控制面与三大离线训练路线流程图

[![在线推理与离线训练流程图](assets/workflow-flowchart.svg)](https://hyfine.github.io/decision-prism/#flow)

### 正交三轴方法家族树（`F1`–`F8`）

[![决策模型方法家族树](assets/family-tree.svg)](https://hyfine.github.io/decision-prism/#maps)

### 五泳道并行演进图（1950 → 2026.12）

[![五泳道并行演进图](assets/evolution-swimlanes.svg)](https://hyfine.github.io/decision-prism/#maps)

### 80 天 SOTA 跃升曲线与精度-延迟帕累托前沿

[![SOTA 轨迹与帕累托前沿](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. 截至 2026-12-04 最新前沿进展速览

1. **Decision Index 0.4.1 全面切换至 100% 私有集计分**：文本池扩至 **363 款模型**（+Jev 1.14 参考），Full 公式升级为 `60% 私有同技能 + 40% 私有新领域`（公开集权重归零以杜绝刷榜）。榜首由 Bittensor SN-92 集成模型 **[REAX 1.4](https://huggingface.co/decisionmodels/REAX-1.4)** 以 **74.78**（ECE **1.86%**，155 ms，88.6B 服务参数）领跑；单模型最快高精度标杆为 **[karpo-decision-31B](https://huggingface.co/MachinePulseAI/karpo-decision-31B)**（**73.86**，94.3 ms）；视觉榜 **Vision 0.4** 收录 101 款模型，榜首 **Piccolo 27B VL** 达 **76.77**。
2. **巨头全面商用、五模态扩张与“输出免费”定价收敛**：
   - **[Google Gemini Decision 1](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)**（11-11）：262K 窗口原生支持文本、图像、音频、视频、PDF 五模态，单请求并发评估高达 1,000 个独立问题，$0.10/M 输入。
   - **[Microsoft-Decision-1.1 GA](https://commandline.microsoft.com/microsoft-decision-model-ga/)**（11-17）：升级至 Gemma-4-26B-A4B MoE，速度翻倍、支持多达 8 张图像，AA Decision Index v2.1 达 **68.0**，$0.042/M 输入。
   - **[Liquid AI d1.3-ultra](https://docs.liquid.ai/lfm/models/decision-models)**：以 **76.4** 登顶 Artificial Analysis Decision Index v2.1，成绩追平满血推理版 Claude Haiku 5.5（76.5），但成本仅为其 **1/47**、速度快 **169 倍**。
   - **[Perplexity Decider v1.3](https://huggingface.co/perplexity-ai/pplx-decider-v1.3)**（$0.02/M 输入 + Apache-2.0 权重，新增 `locate` 片段定位）与 **[OpenAI Decisions API (GPT-6 Luna)](https://developers.openai.com/api/docs/guides/decisions)**（$0.10/M 输入，登陆 Azure Foundry）构成完整商用梯队。
3. **新范式涌现：RL 反哺、System 1.5 与全模态突破**：
   - **[RLCDR](https://arxiv.org/abs/2611.25135)** 与 **[DM-PRM](https://arxiv.org/abs/2611.27068)** 将单次前向决策判官变为无参考 RL 奖励与过程奖励模型，在 ALFWorld 上零样本将 1.5B 策略的 GRPO 提升 **+20 分**。
   - **[IBM Granite Switch 4.1-8B](https://huggingface.co/ibm-granite/granite-switch-4.1-8b)** 实现对话与决策 `aLoRA` 共享 KV 缓存热切换；**[inkling-2-mini-decision](https://huggingface.co/eltokh7/inkling-2-mini-decision)** 将循环 Transformer 自适应深度与共形风险门控融合为 **System 1.5**；**[Jeveration](https://huggingface.co/linlinlinlinsdada/Jeveration)** 将单次前向决策拓展至 78 ms 生成 512×512 图像。
4. **11–12 月深度机理与安全审计的冷水**：
   - [One Offset, Many Models](https://arxiv.org/abs/2611.39674) 揭示 31 款开源权重的大部分增益仅来自单个常量偏移；
   - [Too Fast to Doubt?](https://arxiv.org/abs/2611.27679) 测出两样本提示注入成功率高达 **81.2%**，[Nudging](https://arxiv.org/abs/2611.09264) 发现默认选项可操纵 **97.5–99.9%** 的纯 System-1 决策，[Fast Decisions, Hidden Risks](https://arxiv.org/abs/2611.38709) 在 523 个真实应用中发现 **1,359** 处安全漏洞。

---

## 3. 本地运行与校验

```bash
python3 -m http.server 8787
# 浏览器打开 http://127.0.0.1:8787/#zh
python3 scripts/validate.py
```

详细来源锁定、本地 E1 代码核验边界与版本纪律请阅读 [EVIDENCE.md](EVIDENCE.md)。
