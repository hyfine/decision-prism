<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism 徽标"></a>
</p>

<h1 align="center">Decision Prism · 前沿决策模型全景观测站</h1>
<p align="center"><strong>一次状态输入，折射出校准概率分布，零 Token 文本生成。</strong></p>
<p align="center"><em>中英双语、证据分级的前沿决策模型（System One Models）技术图谱：涵盖六大架构、RLCD/CORA/JevPTS 算法、Decision Index 0.4.1（383 文本 + 104 视觉）与 AA v2.1 榜、48 篇奠基与前沿论文、322 项全量生态及 2026–2027 可证伪趋势。</em></p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong> · <a href="#4-ai-自动日常更新与重构-skill">AI 自动更新 Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img alt="在线交互观测站" src="https://img.shields.io/badge/在线交互观测站-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="中文 Excel 汇总表" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_工作表)-0891B2?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="English Excel" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="快照日期" src="https://img.shields.io/badge/数据快照-2026--12--17-0F172A?style=for-the-badge"></a>
  <a href=".github/workflows/ci.yml"><img alt="CI" src="https://github.com/hyfine/decision-prism/actions/workflows/ci.yml/badge.svg"></a>
</p>

[![Decision Prism 单次前向折射原理图：状态 + 类型化 Schema -> Choice / Noul / Score / Null 校准概率分布](assets/hero-prism.zh.svg)](https://hyfine.github.io/decision-prism/#zh)

---

## 为什么构建 Decision Prism？

自 2026 年 9 月 15 日 TypeSafe AI 发布 [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) 以来，**决策模型（Decision Models / System One Models）** 在短短 93 天内从单一创业 API 演化为席卷整个 AI 基础设施的控制面——Google（`Gemini Decision 2`）、OpenAI、Microsoft、NVIDIA（`Nemotron-3.5-Decision-8B`）、Perplexity、Cloudflare（`Clef 2`）、Liquid AI、IBM、vLLM Semantic Router、SGLang、Ollama、llama.cpp 与 Hugging Face（`transformers.pipeline("decision")`）已全面入局。

与此同时，行业叙事中混杂着大量容易误导工程决策的迷思：“Schema 零报错 = 零幻觉”、“换 Brier Loss = 复现 RLCD”、“单次前向 = 安全无风险”、“总榜高分 = 生产已校准”。**Decision Prism** 通过严格的 **E1–E3 / H / U 证据分级**，提供以下四大核心交付：

| 模块 | 核心内容 | 直达入口 |
|---|---|---|
| **在线交互观测站** | 动态棱镜实验台（温度 $T$、门控 $\tau$、Jeva 开集 Null / Decision Sink $\rho$）、日夜主题 + 中英切换、383 模型可排序主榜、CSV 一键导出与 322 项生态浏览 | [**打开在线交互页 ↗**](https://hyfine.github.io/decision-prism/#zh) |
| **中英双版 Excel 汇总表** | 含 12 个公式驱动工作表：动态总览看板、F1–F8 分类、DI 0.4.1 文本榜（383 池）、Vision 0.4 视觉榜（104 模型）、18 项商用 API、40 款开源模型深度剖析、14 项免训练技术、48 篇论文、322 项生态、时间线与 12 条趋势 | [**中文汇总表 (.xlsx)**](data/Decision_Prism_Landscape_ZH.xlsx) · [**English (.xlsx)**](data/Decision_Prism_Landscape_EN.xlsx) |
| **深度技术指南** | 统一数学接口、Brier 严格适当性证明、OpenJev-RLCD 两阶段梯度、Jeva 独立候选记忆、D3/Kev/Laya 源码级对比、`JevPTS` 与 `Decision Sink` 及业务选型矩阵 | [**中文技术指南**](docs/guide.zh-CN.md) · [**English Guide**](docs/guide.en.md) |
| **2026 → 2027 趋势研判** | 12 条锚定 2026 年 10–12 月最新论文（`JevPTS`、`Decision Sink`、`DeciderGraph`、`RLCDR`、`DM-PRM`、`One Offset`、`Too Fast to Doubt?`）的趋势判断，每条附带明确证伪条件 | [**中文趋势分析**](docs/trends-2026-2027.zh-CN.md) · [**English Trends**](docs/trends-2026-2027.en.md) |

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

### 93 天 SOTA 跃升曲线与精度-延迟帕累托前沿

[![SOTA 轨迹与帕累托前沿](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. 截至 2026-12-17 最新前沿进展速览

1. **Decision Index 0.4.1（383 文本 + 104 视觉）与 8B 双向毫秒级破局**：文本池扩容至 **383 款模型**（commit `bc93d1d519`），榜首仍由 Bittensor SN-92 集成模型 **[REAX 1.4](https://huggingface.co/decisionmodels/REAX-1.4)** 以 **74.78**（ECE **1.86%**，155 ms）领跑，新晋 **Kestrel 27B v1**（`71.40`，**1.77% ECE**）与 **PKU-KCL-Meteor-27B v1.5**（`70.41`，**87.9 ms**）；**NVIDIA** 于 12 月 15 日开源 8.49B 双向骨干 **[Nemotron-3.5-Decision-8B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4)**（NVFP4 中位仅 **18.3 ms**，模型卡明确警示置信分未校准，上线前须本地重校准）；**Cloudflare** 于 12 月 11 日发布 Apache-2.0 **[Clef 2](https://huggingface.co/Cloudflare/clef-2)**（`Qwen4-35B-A3B` MoE，支持多达 32 张图像，公开 76.80 vs 全私有 Full 61.73）；视觉榜 **Vision 0.4** 扩至 **104 款模型**，榜首 **Piccolo 27B VL** 达 **76.77**。
2. **二代旗舰商用 API 与五模态加速**：
   - **[Google Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)**（12-15）：相比初代大涨 **+13 分**，以 **79 分**并列登顶 Artificial Analysis Decision Index v2.1，端到端延迟降至 **120–170 ms**，维持 **$0.10/M 输入 · $0 输出**，可 <1 秒扫描 100 份 PDF 合同并直接路由原始通话音频（无需 STT）。
   - **[Liquid AI d1.3-ultra](https://docs.liquid.ai/lfm/models/decision-models)**（AA **76.4**，ClaimBench 99.85%，仅 1/47 成本追平满血 Claude Haiku 5.5）、**[Perplexity Decider v1.3](https://huggingface.co/perplexity-ai/pplx-decider-v1.3)**（$0.01–$0.02/M + Apache-2.0，AA **70**）、**[Microsoft-Decision-1.1](https://commandline.microsoft.com/microsoft-decision-model-ga/)**（Gemma-4-26B-A4B，AA **68**）及 **[OpenAI GPT-6 Luna](https://developers.openai.com/api/docs/guides/decisions)** 构成完整商用梯队。
3. **12 月算法与工程新范式**：
   - **[JevPTS](https://arxiv.org/abs/2612.15110)** 提出**预填充时扩展（Prefill-Time Scaling）**：在单次前向中重复 `(state, question, options)`，**零输出 token** 即在 32 项指标中提升 29 项（JevBench 77.92% → **83.55%**）。
   - **[Decision Sink](https://arxiv.org/abs/2612.16699)** 揭示证据不足时闭集模型高置信错答率达 **33–39%**，免训练追加一个证据无关吸收项即可骤降至 **2–4%**。
   - **[DeciderGraph](https://arxiv.org/abs/2612.12067)**（9B 决策模型 + 确定性流程图，成本降 **9–170×**）、**[gwskills](https://arxiv.org/abs/2612.10543)**（技能加载率 **8% → 96%**）、**[Question-Bottleneck Scoring](https://arxiv.org/abs/2612.15884)**（金融反欺诈增量增益）及 **[RLCDR](https://arxiv.org/abs/2611.25135) / [DM-PRM](https://arxiv.org/abs/2611.27068)** 全面验证生产价值。
4. **深度机理、风险控制与安全现实主义**：
   - [Careful with your Decisions](https://arxiv.org/abs/2612.11370) 揭示与主力对话 LLM 共享底座的低价决策模型可被用作廉价越狱与蒸馏代理；
   - Scale AI（[2612.12159](https://arxiv.org/abs/2612.12159)）发现 Jev 误放 **37%** 自身能答对的错答，须提供参考答案；
   - [Confidence Is Not a Promise](https://arxiv.org/abs/2610.36311) 证实点估计阈值 147/190 次违约，而 **Learn-then-Test** 全部达标；叠加 [One Offset](https://arxiv.org/abs/2611.39674)、[Too Fast to Doubt?](https://arxiv.org/abs/2611.27679)（81.2% 注入）与 [Fast Decisions, Hidden Risks](https://arxiv.org/abs/2611.38709)（1,359 处漏洞）。

---

## 3. 本地运行与一键构建校验

```bash
python3 -m http.server 8787
# 浏览器打开 http://127.0.0.1:8787/#zh

# 离线确定性一键重建并执行全量校验（JSON / 双语 Excel / SVG / 链接 / JS / Skill）：
python3 scripts/build_all.py

# 先拉取最新上游主榜与生态快照，再全量重建并校验：
python3 scripts/build_all.py --fetch
```

详细来源锁定、本地 E1 代码核验边界与版本纪律请阅读 [EVIDENCE.md](EVIDENCE.md) 与 [CHANGELOG.md](CHANGELOG.md)。

---

## 4. AI 自动日常更新与重构 Skill

本仓库内置可复用的 AI Agent Skill —— **[`decision-prism-update`](.github/skills/decision-prism-update/SKILL.md)**（配套字段 Schema 与核验清单见 [`references/update-checklist.md`](.github/skills/decision-prism-update/references/update-checklist.md)）。下次只需让 AI 编程助手（GitHub Copilot CLI / VS Code Copilot / Claude Code / Codex）调用该 Skill，即可全自动完成：上游榜单拉取 → 全网论文/开源仓库/厂商动态检索 → 中英双语 SSOT 更新 → 全局仓库审视与代码重构 → 双语 Excel/SVG 重建与全量校验 → 提交推送。

### Skill 存放位置与可选全局安装

- **仓库内置（VS Code Copilot / Copilot CLI 打开本仓库自动发现）：** `.github/skills/decision-prism-update/SKILL.md`
- **可选安装到用户全局目录（跨目录随时调用）：**

```bash
# GitHub Copilot CLI / VS Code 用户级 Skill
mkdir -p ~/.copilot/skills
cp -r .github/skills/decision-prism-update ~/.copilot/skills/

# Claude Code 用户级 Skill（可选）
mkdir -p ~/.claude/skills
cp -r .github/skills/decision-prism-update ~/.claude/skills/
```

### 常用触发指令（直接复制发给 AI）

| 运行模式 | 推荐提示词 |
|---|---|
| **全量日常更新 + 全局重构（默认）** | `/decision-prism-update` — 或发送：*“使用 `decision-prism-update` skill，拉取最新的 Jev Decision Index 文本/视觉榜与 awesome-decision-models，全网检索 `SNAPSHOT_DATE` 之后的最新 Decision Models 论文、开源仓库与厂商动态，更新中英双语数据/Excel/SVG/文档，全局审视并按需 refactor，跑通 `python3 scripts/build_all.py` 与 `node --check assets/app.js` 后提交推送。”* |
| **仅刷新主榜与生态快照** | *“以 Leaderboard & Ecosystem Refresh 模式运行 `decision-prism-update`：执行 `python3 scripts/fetch_upstream.py`，同步 `SNAPSHOT_DATE` 与锁定 commit，执行 `python3 scripts/build_all.py` 并提交。”* |
| **仅全局审计与代码重构** | *“以 Audit & Refactor 模式运行 `decision-prism-update`：全面审视 `scripts/`、`assets/`、`index.html`、Excel 公式、SVG 与 CI，修复漂移或优化交互体验，并通过 `python3 scripts/build_all.py` 验证。”* |
