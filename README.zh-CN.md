<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img src="assets/prism-mark.svg" width="80" height="80" alt="Decision Prism 徽标"></a>
</p>

<h1 align="center">Decision Prism · 前沿决策模型全景观测站</h1>
<p align="center"><strong>一次状态输入，折射出校准概率分布，零 Token 文本生成。</strong></p>
<p align="center"><em>中英双语、证据分级的前沿决策模型（System One Models）技术图谱：涵盖六大架构、RLCD/CORA/JevPTS/双速自蒸馏算法、Decision Index 0.4.1（406 文本 + 107 视觉）与 AA v2.1 榜、58 篇奠基与前沿论文、328 项全量生态及 2026–2027 可证伪趋势。</em></p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong> · <a href="#4-ai-自动日常更新与重构-skill">AI 自动更新 Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/decision-prism/#zh"><img alt="在线交互观测站" src="https://img.shields.io/badge/在线交互观测站-hyfine.github.io%2Fdecision--prism-4338CA?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_ZH.xlsx"><img alt="中文 Excel 汇总表" src="https://img.shields.io/badge/Excel_汇总表-简体中文_(12_工作表)-0891B2?style=for-the-badge"></a>
  <a href="data/Decision_Prism_Landscape_EN.xlsx"><img alt="English Excel" src="https://img.shields.io/badge/Excel_Workbook-English_(12_Sheets)-059669?style=for-the-badge"></a>
  <a href="EVIDENCE.md"><img alt="快照日期" src="https://img.shields.io/badge/数据快照-2026--12--22-0F172A?style=for-the-badge"></a>
  <a href=".github/workflows/ci.yml"><img alt="CI" src="https://github.com/hyfine/decision-prism/actions/workflows/ci.yml/badge.svg"></a>
</p>

[![Decision Prism 单次前向折射原理图：状态 + 类型化 Schema -> Choice / Noul / Score / Null 校准概率分布](assets/hero-prism.zh.svg)](https://hyfine.github.io/decision-prism/#zh)

---

## 为什么构建 Decision Prism？

自 2026 年 9 月 15 日 TypeSafe AI 发布 [Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) 以来，**决策模型（Decision Models / System One Models）** 在 98 天内从单一创业 API 演化为席卷整个 AI 基础设施的控制面——Google（`Gemini Decision 2`）、Fastino（`GLiDE v1.3`）、TypeSafe（`Jev 1.16 LTSafe`）、OpenAI、Microsoft、NVIDIA（`Nemotron-3.5-Decision-8B`）、Perplexity、Cloudflare（`Clef 2`）、Subquadratic（`SubQ Snap 1.3`）、Liquid AI、Nace（`Drex Max v2`）、IBM、vLLM Semantic Router、SGLang、Ollama、llama.cpp 与 Hugging Face（`transformers.pipeline("decision")`）已全面入局。

与此同时，行业叙事中混杂着大量容易误导工程决策的迷思：“Schema 零报错 = 零幻觉”、“换 Brier Loss = 复现 RLCD”、“单次前向 = 安全无风险”、“总榜高分 = 生产已校准”。**Decision Prism** 通过严格的 **E1–E3 / H / U 证据分级**，提供以下四大核心交付：

| 模块 | 核心内容 | 直达入口 |
|---|---|---|
| **在线交互观测站** | 动态棱镜实验台（温度 $T$、门控 $\tau$、Jeva 开集 Null / Decision Sink $\rho$）、日夜主题 + 中英切换、406 模型可排序主榜、CSV 一键导出与 328 项生态浏览 | [**打开在线交互页 ↗**](https://hyfine.github.io/decision-prism/#zh) |
| **中英双版 Excel 汇总表** | 含 12 个公式驱动工作表：动态总览看板、F1–F8 分类、DI 0.4.1 文本榜（406 池）、Vision 0.4 视觉榜（107 模型）、20 项商用 API、44 款开源模型深度剖析、14 项免训练技术、58 篇论文、328 项生态、时间线与 12 条趋势 | [**中文汇总表 (.xlsx)**](data/Decision_Prism_Landscape_ZH.xlsx) · [**English (.xlsx)**](data/Decision_Prism_Landscape_EN.xlsx) |
| **深度技术指南** | 统一数学接口、Brier 严格适当性证明、OpenJev-RLCD 两阶段梯度、Jeva 独立候选记忆、D3/GLiDE 架构对照、`JevPTS`、`Decision Sink`、双速自蒸馏与业务选型矩阵 | [**中文技术指南**](docs/guide.zh-CN.md) · [**English Guide**](docs/guide.en.md) |
| **2026 → 2027 趋势研判** | 12 条锚定 2026 年 10–12 月最新论文（`One Model Two Speeds`、`S1Skills`、`PACT`、`Slot-2 偏置`、`JevPTS`、`Decision Sink`、`DeciderGraph`、`RLCDR`）的趋势判断，每条附带明确证伪条件 | [**中文趋势分析**](docs/trends-2026-2027.zh-CN.md) · [**English Trends**](docs/trends-2026-2027.en.md) |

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

### 98 天 SOTA 跃升曲线与实时精度-延迟帕累托前沿

[![SOTA 轨迹与帕累托前沿](assets/trajectory-pareto.svg)](https://hyfine.github.io/decision-prism/#maps)

---

## 2. 截至 2026-12-22 最新前沿进展速览

1. **Decision Index 0.4.1 突破 406 文本 + 107 视觉模型，视觉首破 1% ECE**：文本榜（commit `3c7e6c3ed7`）官方参考升级为 **[Jev 1.16](https://docs.typesafe.ai/changelog)**（**`66.25`** 分，较 `Jev 1.14` 暴涨 `+6.01`）；**[Duumvir Decider (31B)](https://huggingface.co/tardellirs/duumvir-decider)** 升至 #1（**74.31**），全新 Apache-2.0 **[REAX 1.5](https://huggingface.co/decisionmodels/REAX-1.5)** 以 **74.03**（ECE `2.06%`，**62.0 ms** — 比前代 `REAX 1.4` 快 **2.5 倍**）位列 #2 并统治帕累托前沿；**Seligo2-31B**（#27，Apache-2.0）与 **H2O Lightning 27B v2.0**（#32）以 **`1.34%` ECE** 并列前 35 名最佳校准；视觉榜 **Vision 0.4** 由 **[JDI Decision 1.6 (27B)](https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6)** 以 **78.39** 及 **`0.99%` ECE** 刷新榜首（首个亚 1% ECE 视觉冠军），Apache-2.0 **[sleabhac](https://huggingface.co/plantwaterer/sleabhac)** 以 `77.08` 居次席。
2. **商用 API 格局刷新（GLiDE v1.3 登顶 AA、Jev 1.16 首个 LTSafe、SubQ Snap 393K）**：
   - **[Fastino GLiDE v1.3](https://arxiv.org/abs/2611.26509)** 以未舍入 **`79.14`** 登顶 AA Decision Index v2.1，百万任务成本从 v1.2 的 `$780` 断崖式降至 **`$142`**（降幅 5.5 倍），并公开完整架构论文；
   - **[Google Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)** 以 **`78.63`**（显示并列 `79`，Brier **`0.14`**，**123 ms**/任务，移除 v1 的 `0.01–0.99` 截断）领跑速度-精度前沿；
   - **[SubQ Snap 1.3](https://subq.ai/subq-snap-1-2)** 以 **`76.9`**（`138 ms`，`$137/1M` 任务，线性 SSA **393K** 上下文）位居 AA #3；**[TypeSafe Jev 1.16](https://docs.typesafe.ai/changelog)** 推出首个 **24 个月保障 LTSafe** 版本；**[Nace Drex Max v2](https://console.nace.ai/docs/drex/reference/models)**（`$0.04/M`，262K）配套发布官方 MCP 与 Claude Code / OpenCode / Pi 命令门控。
3. **12 月中下旬算法、临床与大规模技能路由突破**：
   - **[One Model, Two Speeds](https://arxiv.org/abs/2612.31084)** 将推理链边缘分布自蒸馏入同一模型的单次前向决策模式；**[S1Skills](https://arxiv.org/abs/2612.33864)** 在 **10,000** 噪声技能库上以 **31×** 于 LLM Judge 的速度带来 `+18–23%` 端到端智能体奖励；**[临床医生核验评审](https://arxiv.org/abs/2612.09244)**（8,496 项评分）证实 Jev 1.14 达 **98.0%** 一致率（优于 Gemini 3.8 Flash 的 94.0%，成本便宜 **71 倍**）；**[BridgeJEV](https://arxiv.org/abs/2612.34670)** 将数字病理反转翻转率压至 **0.21%**；**[DECIDE](https://arxiv.org/abs/2612.28106)** 发布 4,867 道真实人机通话音频决策基准。
4. **判官偏置、水印溯源与安全现实主义**：
   - [Order-Blind, or Just Blind to the Test?](https://arxiv.org/abs/2612.34397) 揭露传统首尾检验漏检的 **“2 号槽偏好”**（平均分看似平稳，实则约 1/5 样本翻转，双序平均可显著改善）；
   - [Is a Decision Model a Less Biased Judge Than Its Backbone?](https://arxiv.org/abs/2612.33819)（26.7 万条判断）实证 Clef 虽比单 token 底座更稳健，但 **27B CoT 底座在准确率（90.1% vs 77.5%）与抗从众偏置上反超**；
   - [PACT](https://arxiv.org/abs/2612.34308) 提出首个仅凭下游动作即可检验的 System One 版权水印框架；叠加 [Careful with your Decisions](https://arxiv.org/abs/2612.11370)（共享底座代理攻击）与 [Decision Sink](https://arxiv.org/abs/2612.16699)（证据不足错答率 `33–39% → 2–4%`）。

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
