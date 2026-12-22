#!/usr/bin/env python3
"""
Generate two publication-grade Excel workbooks from data/prism_data.json:
  - data/Decision_Prism_Landscape_EN.xlsx (English edition)
  - data/Decision_Prism_Landscape_ZH.xlsx (Simplified Chinese edition)

Features:
  - 12 structured sheets per workbook
  - Formula-driven Dashboard (COUNTA, COUNTIF, AVERAGE, MAX, MIN)
  - Consistent scientific-prism palette, frozen panes, auto-filters, wrapped text, clickable URLs
"""
import json
from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "prism_data.json"

# Palette (Editorial Prism)
NAVY = "0F172A"
INDIGO = "312E81"
TEAL = "0F766E"
AMBER = "B45309"
SLATE_LIGHT = "F8FAFC"
SLATE_ALT = "F1F5F9"
BORDER_COLOR = "CBD5E1"
LINK_BLUE = "1D4ED8"
ACCENT_BG = "EEF2FF"

THIN_SIDE = Side(border_style="thin", color=BORDER_COLOR)
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

FONT_TITLE = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
FONT_SUB = Font(name="Calibri", size=10, italic=True, color="334155")
FONT_HDR = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
FONT_BODY = Font(name="Calibri", size=10, color="0F172A")
FONT_BOLD = Font(name="Calibri", size=10, bold=True, color="0F172A")
FONT_LINK = Font(name="Calibri", size=10, color=LINK_BLUE, underline="single")
FONT_KPI = Font(name="Calibri", size=12, bold=True, color=INDIGO)

FILL_TITLE = PatternFill("solid", fgColor=NAVY)
FILL_HDR = PatternFill("solid", fgColor=INDIGO)
FILL_HDR_TEAL = PatternFill("solid", fgColor=TEAL)
FILL_ZEBRA = PatternFill("solid", fgColor=SLATE_ALT)
FILL_WHITE = PatternFill("solid", fgColor="FFFFFF")
FILL_SUB = PatternFill("solid", fgColor=ACCENT_BG)

ALIGN_WRAP = Alignment(vertical="top", horizontal="left", wrap_text=True)
ALIGN_CENTER = Alignment(vertical="center", horizontal="center", wrap_text=True)
ALIGN_NUM = Alignment(vertical="top", horizontal="right")

def style_banner(ws, title, subtitle, ncols, header_fill=FILL_TITLE):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    c1 = ws.cell(row=1, column=1, value=title)
    c1.font = FONT_TITLE
    c1.fill = header_fill
    c1.alignment = Alignment(vertical="center", horizontal="left", indent=1)
    ws.row_dimensions[1].height = 30

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
    c2 = ws.cell(row=2, column=1, value=subtitle)
    c2.font = FONT_SUB
    c2.fill = FILL_SUB
    c2.alignment = Alignment(vertical="center", horizontal="left", indent=1)
    ws.row_dimensions[2].height = 22

def write_table(ws, start_row, headers, rows, col_widths, url_cols=None, num_cols=None, hdr_fill=FILL_HDR):
    url_cols = set(url_cols or [])
    num_cols = set(num_cols or [])
    ws.row_dimensions[start_row].height = 24
    for col_i, h in enumerate(headers, 1):
        c = ws.cell(row=start_row, column=col_i, value=h)
        c.font = FONT_HDR
        c.fill = hdr_fill
        c.alignment = ALIGN_CENTER
        c.border = CELL_BORDER

    for r_idx, row in enumerate(rows, start=start_row + 1):
        fill = FILL_ZEBRA if (r_idx - start_row) % 2 == 0 else FILL_WHITE
        max_lines = 1
        for c_idx, val in enumerate(row, 1):
            c = ws.cell(row=r_idx, column=c_idx, value=val)
            c.fill = fill
            c.border = CELL_BORDER
            if c_idx in url_cols and isinstance(val, str) and val.startswith("http"):
                c.hyperlink = val
                c.font = FONT_LINK
                c.alignment = ALIGN_WRAP
            elif c_idx in num_cols:
                c.font = FONT_BODY
                c.alignment = ALIGN_NUM
            else:
                c.font = FONT_BOLD if c_idx == 1 else FONT_BODY
                c.alignment = ALIGN_WRAP
            if isinstance(val, str):
                w = col_widths[c_idx - 1] if c_idx - 1 < len(col_widths) else 20
                lines = max(1, (len(val) // max(10, int(w * 0.9))) + val.count("\n") + 1)
                if lines > max_lines:
                    max_lines = lines
        ws.row_dimensions[r_idx].height = min(96, max(20, max_lines * 15))

    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    end_row = start_row + len(rows)
    if rows:
        ws.auto_filter.ref = f"A{start_row}:{get_column_letter(len(headers))}{end_row}"
    ws.freeze_panes = f"A{start_row + 1}"
    ws.views.sheetView[0].showGridLines = True

def build_workbook(data, lang="en"):
    wb = openpyxl.Workbook()
    zh = (lang == "zh")
    meta = data["meta"]
    text_lb = data["decision_index_text"]
    vis_lb = data["decision_index_vision"]

    # Sheet names (count-agnostic so formulas never go stale across updates)
    S = {
        "readme": "说明_README" if zh else "README",
        "dash": "总览看板_Dashboard" if zh else "Dashboard",
        "tax": "方法家族_Taxonomy" if zh else "Taxonomy_F1_F8",
        "text": "文本榜单_DI_0.4.1" if zh else "Decision_Index_Text",
        "vision": "视觉榜单_Vision_0.4" if zh else "Decision_Index_Vision",
        "apis": "商用托管API" if zh else "Hosted_APIs",
        "open": "开源模型详表" if zh else "Open_Models_Deep",
        "inf": "免训练推理技术" if zh else "Inference_Techniques",
        "papers": "前沿论文全表" if zh else "Papers_Full",
        "eco": "评测与全量生态" if zh else "Ecosystem_Full",
        "time": "发展时间轨迹" if zh else "Timeline",
        "trends": "趋势与可证伪预测" if zh else "Trends_2026_2027",
    }

    snap_date = meta["snapshot_date"]
    aa_date = meta.get("aa_snapshot_date", snap_date)
    st = meta["stats"]
    di_commit = text_lb["commit"][:10]
    di_date = text_lb["snapshot_utc"][:10]
    vis_date = vis_lb["snapshot_utc"][:10]
    aw_src = meta["sources"]["awesome_list"]
    top_text_name = st.get("top_text_model", "Duumvir Decider (31B)")
    top_vis_name = st.get("top_vision_model", "JDI Decision 1.6 (27B)")
    jev_ref_name = (text_lb.get("jev_reference") or {}).get("name", "Jev 1.16")
    cal_rows = [r for r in text_lb["rows"] if r.get("ece_pct") is not None]
    cal_rows.sort(key=lambda r: (r["ece_pct"], r["rank"]))
    best_ece_note = " / ".join(f"{r['name']} {r['ece_pct']}%" for r in cal_rows[:2]) if cal_rows else "Lower is better"

    # 1. README
    ws = wb.active
    ws.title = S["readme"]
    style_banner(
        ws,
        f"Decision Prism · 前沿决策模型（System One）技术全景汇总表（截至 {snap_date}）" if zh else f"Decision Prism · Frontier Decision Models Landscape Workbook (As of {snap_date})",
        "开源仓库：https://github.com/hyfine/decision-prism  |  在线交互页：https://hyfine.github.io/decision-prism/" if zh else "Repo: https://github.com/hyfine/decision-prism  |  Interactive Site: https://hyfine.github.io/decision-prism/",
        2
    )
    readme_rows = [
        ("快照日期 / Snapshot Date", f"{snap_date} (UTC)"),
        ("核心定位 / Scope", "系统梳理非自回归/类型化概率决策模型（Choice / Noul / Score / Null）的架构、训练、校准、推理、评测与生态。" if zh else f"Evidence-grounded synthesis of non-autoregressive & typed probabilistic decision models (Choice, Noul, Score, Null): architectures, RLCD/CORA training, calibration, runtimes, leaderboards, and {st['awesome_total']} ecosystem resources."),
        ("主榜来源 / Primary Leaderboard", f"{text_lb['edition']} (commit {di_commit}, {di_date}, {text_lb['total_models']} Text + {jev_ref_name} ref) & {vis_lb['edition']} ({vis_lb['total_models']} Vision models, {vis_date}); Artificial Analysis Decision Index v2.1 ({aa_date})."),
        ("生态清单来源 / Ecosystem Index", f"{aw_src} ({st['awesome_total']} items) + system-one-models.com/new/ + local E1 audits of Jeva, Kev, Laya, OpenJev-RLCD, vLLM-SR."),
        ("证据分级 / Evidence Grades", "E1 = 本地代码/配置/CPU实证核查；E2 = 官方论文/模型卡/发布文档；E3 = 独立基准/第三方复现审计；H = 黑盒推断假说；U = 未公开/证据不足。" if zh else "E1 = Local source/config/CPU check; E2 = Official paper/model card/docs; E3 = Independent benchmark/audit; H = Black-box hypothesis; U = Undisclosed."),
        ("工作表导航 / Sheets (12)", " | ".join(S.values())),
        ("版本纪律 / Version Discipline", "Decision Index 0.4.1 Full 分数采用 60% 私有同技能 + 40% 私有新领域（公开集权重为 0%），与旧版 0.3.2（含 20% 公开集）口径不同，不可混比。" if zh else "Decision Index 0.4.1 Full uses 60% private same-skills + 40% private new-domains (0% public weight); do not mix directly with legacy 0.3.2 scores."),
        ("许可声明 / License", "Workbook & synthesis under CC-BY-4.0 / MIT; cited models, papers, and datasets retain their original upstream licenses.")
    ]
    write_table(ws, 4, ["项目" if zh else "Field", "详细说明" if zh else "Description"], readme_rows, [32, 105])

    # 2. Dashboard (with dynamic Excel formulas!)
    ws_d = wb.create_sheet(S["dash"])
    style_banner(
        ws_d,
        "总览看板 Dashboard（实时公式自动汇总各分表）" if zh else "Executive Dashboard (Live Formula Aggregations Across All Sheets)",
        "自动统计各分表条目数、榜单最高分/平均分、最低 ECE 与中位延迟" if zh else "Auto-calculated counts, leaderboard highs/averages, best ECE, and median latency via live Excel formulas",
        4, FILL_HDR_TEAL
    )
    t_text = f"'{S['text']}'"
    t_vis = f"'{S['vision']}'"
    t_api = f"'{S['apis']}'"
    t_open = f"'{S['open']}'"
    t_inf = f"'{S['inf']}'"
    t_pap = f"'{S['papers']}'"
    t_eco = f"'{S['eco']}'"
    t_tax = f"'{S['tax']}'"
    t_trd = f"'{S['trends']}'"

    dash_rows = [
        ("方法家族总数 (F1–F8)" if zh else "Canonical Method Families (F1–F8)", f"=COUNTA({t_tax}!A5:A50)", "个核心家族" if zh else "Orthogonal taxonomy families", "Readout × Learning × Execution"),
        (f"{text_lb['edition']} 文本模型库总数" if zh else f"{text_lb['edition']} Text Pool (Upstream)", text_lb["total_models"], "全量评测模型（+Jev 参考）" if zh else "Total evaluated text models (+Jev ref)", f"Snapshot {di_date} (commit {di_commit})"),
        ("本表收录文本榜单精选行" if zh else "Text Leaderboard Rows Included Here", f"=COUNTA({t_text}!B5:B500)", "含 Top 85 + 关键开源/轻量模型 + Jev" if zh else "Top 85 + notable small/open models + Jev", f"Sheet: {S['text']}"),
        ("文本榜最高 Full 分数" if zh else "Top Text Full Score (DI 0.4.1)", f"=MAX({t_text}!D5:D500)", f"{top_text_name} (60% Priv Same + 40% Priv New)" if zh else f"{top_text_name} (100% private Full formula)", "0.60×PrivSame + 0.40×PrivNew"),
        ("文本榜入选均值 Full 分数" if zh else "Average Text Full Score (Included)", f"=ROUND(AVERAGE({t_text}!D5:D500),2)", "入选模型平均分" if zh else "Mean Full score across included rows", "Public weight = 0% in v0.4.1"),
        ("文本榜最低 ECE (%)" if zh else "Best (Lowest) Text ECE (%)", f"=MIN({t_text}!G5:G500)", "百分比，越低越校准" if zh else "Lower is better calibrated", best_ece_note),
        (f"视觉榜单模型数 ({vis_lb['edition']})" if zh else f"{vis_lb['edition']} Models", f"=COUNTA({t_vis}!B5:B500)", f"全量 {vis_lb['total_models']} 款视觉决策模型" if zh else f"All {vis_lb['total_models']} evaluated vision models", f"Snapshot {vis_date}"),
        ("视觉榜最高 Full 分数" if zh else "Top Vision Full Score", f"=MAX({t_vis}!D5:D500)", top_vis_name, vis_lb["edition"]),
        ("商用托管 API 厂商/产品数" if zh else "Hosted Commercial Decision APIs", f"=COUNTA({t_api}!A5:A100)", "覆盖 Gemini 2 / Jev / OpenAI / MS / Pplx / Liquid / Clef 2 等" if zh else "Gemini 2, Jev, OpenAI Luna, MS 1.1, Pplx, Liquid, Clef 2, etc.", "All major vendors bill input only ($0 output)"),
        ("深度剖析开源模型/家族条目" if zh else "Deep-Audited Open Model Families", f"=COUNTA({t_open}!A5:A200)", "结合本地源码 E1 核查与最新开源发布" if zh else "Combining local E1 audits & Nov–Dec 2026 releases", "Includes Nemotron-3.5-8B, Clef 2, Jeva, D3, Kev, Laya, GS1"),
        ("免训练与推理侧优化技术" if zh else "Inference-Only / Training-Free Techniques", f"=COUNTA({t_inf}!A5:A100)", "含 JevPTS、Decision Sink、Tree-Attention、P(Yes) 等" if zh else "JevPTS, Decision Sink, Tree-Attention, P(Yes), SGLang, SemIf", "Essential fair baselines"),
        ("精选前沿与奠基论文数" if zh else "Curated Landmark & Frontier Papers", f"=COUNTA({t_pap}!A5:A250)", f"1950 Brier 至 {data['papers'][-1]['date']} arXiv" if zh else f"1950 Brier through {data['papers'][-1]['date']} arXiv", "All verified with primary URLs"),
        ("生态全量条目数 (Awesome Index)" if zh else "Full Ecosystem Entries (Awesome Index)", f"=COUNTA({t_eco}!B5:B1000)", f"12 个生态分类（{snap_date} 同步）" if zh else f"12 ecosystem categories (synced {snap_date})", "Hosted, Open, Runtimes, SDKs, Apps, Benchmarks"),
        ("2026→2027 可证伪前沿趋势" if zh else "Falsifiable Frontier Trends (2026→2027)", f"=COUNTA({t_trd}!A5:A50)", "每条均附实证依据与证伪条件" if zh else "Each paired with evidence & explicit falsifier", f"Sheet: {S['trends']}"),
    ]
    write_table(
        ws_d, 4,
        ["核心指标" if zh else "Metric", "数值 / 公式" if zh else "Value / Formula", "说明" if zh else "Notes", "数据来源" if zh else "Source"],
        dash_rows, [38, 18, 48, 38], num_cols=[2], hdr_fill=FILL_HDR_TEAL
    )
    for r in range(5, 5 + len(dash_rows)):
        ws_d.cell(row=r, column=2).font = FONT_KPI

    # Also add AA Decision Index v2.1 sub-table on Dashboard below row 21
    aa_start = 5 + len(dash_rows) + 2
    ws_d.merge_cells(start_row=aa_start, start_column=1, end_row=aa_start, end_column=4)
    c_aa = ws_d.cell(row=aa_start, column=1, value=f"Artificial Analysis Decision Index v2.1 亮点对照（{aa_date}）" if zh else f"Artificial Analysis Decision Index v2.1 Highlights ({aa_date})")
    c_aa.font = FONT_HDR
    c_aa.fill = FILL_TITLE
    ws_d.row_dimensions[aa_start].height = 24
    aa_rows = [[x["model"], x["score"], f"Brier={x['brier']} | {x['cost_1m_tasks']} | {x['latency']}", x["note"]] for x in data["aa_highlights"]]
    write_table(
        ws_d, aa_start + 1,
        ["模型" if zh else "Model", "AA v2.1 分数" if zh else "AA v2.1 Score", "校准 / 成本 / 延迟" if zh else "Brier / Cost / Latency", "关键观察" if zh else "Key Takeaway"],
        aa_rows, [38, 18, 48, 38], num_cols=[2], hdr_fill=FILL_HDR
    )
    ws_d.freeze_panes = "A5"

    # 3. Taxonomy F1-F8
    ws_t = wb.create_sheet(S["tax"])
    style_banner(
        ws_t,
        "决策模型八大核心方法家族（F1–F8）· 正交三轴分类体系" if zh else "Eight Canonical Method Families (F1–F8) · Orthogonal 3-Axis Taxonomy",
        "表示与读出（Readout）× 学习信号（Learning）× 执行拓扑（Execution）" if zh else "Representation & Readout × Learning Signal × Execution Topology",
        9
    )
    tax_rows = []
    for f in data["families"]:
        tax_rows.append([
            f["id"],
            f["code_zh"] if zh else f["code"],
            f["axis_readout"],
            f["axis_learning"],
            f["axis_execution"],
            f["formula"],
            f["zh_summary"] if zh else f["en_summary"],
            f["pros_zh"] if zh else f["pros_en"],
            (f["limits_zh"] if zh else f["limits_en"]) + "\n[" + ", ".join(f["exemplars"]) + "]"
        ])
    write_table(
        ws_t, 4,
        ["编号", "方法家族", "读出轴", "学习信号轴", "执行方式轴", "核心公式", "机制概述", "核心优势", "边界局限与代表作"] if zh else
        ["ID", "Method Family", "Readout Axis", "Learning Axis", "Execution Axis", "Core Formula", "Mechanism Summary", "Key Strengths", "Limits & Exemplars"],
        tax_rows, [8, 28, 24, 24, 24, 34, 44, 36, 44]
    )

    # 4. Decision Index Text 0.4.1
    ws_txt = wb.create_sheet(S["text"])
    style_banner(
        ws_txt,
        f"Jev {text_lb['edition']} 文本主榜（{di_date} 快照，全池 {text_lb['total_models']} 模型）" if zh else f"Jev {text_lb['edition']} Text Leaderboard ({di_date} Snapshot, {text_lb['total_models']}-Model Pool)",
        f"Full 公式：{text_lb['formula']} | 延迟硬件：{text_lb['hardware']} | Commit: {di_commit}" if zh else f"Full Formula: {text_lb['formula']} | Hardware: {text_lb['hardware']} | Commit: {di_commit}",
        13
    )
    txt_rows = []
    # Add Jev reference first or sorted? Put Jev reference with Rank = Ref (0) or at bottom — put right after rank 100 or at row 1 marked REF
    jev = text_lb["jev_reference"]
    for m in text_lb["rows"]:
        txt_rows.append([
            m["rank"], m["name"], m["org"], m["full_score"], m["public_score"], m["raw_score"],
            m["ece_pct"], m["brier"], m["median_ms"], m["p95_ms"], m["params_label"],
            f"{m['kind']} / {m['technique']} | {m['base_model']}", m["url"]
        ])
    txt_rows.append([
        "REF", jev["name"], jev["org"], jev["full_score"], jev["public_score"], jev["raw_score"],
        jev["ece_pct"], jev["brier"], jev["median_ms"], jev["p95_ms"], jev["params_label"],
        "hosted API (network RTT latency)", jev["url"]
    ])
    write_table(
        ws_txt, 4,
        ["排名", "模型名称", "机构/作者", "Full 分数", "Public 分数", "Raw 分数", "ECE (%↓)", "Brier (↓)", "中位延迟(ms)", "p95延迟(ms)", "服务参数量", "类型 / 底座", "主源链接"] if zh else
        ["Rank", "Model Name", "Org / Author", "Full Score", "Public Score", "Raw Score", "ECE (%↓)", "Brier (↓)", "Median (ms)", "p95 (ms)", "Served Params", "Kind / Base Model", "Primary URL"],
        txt_rows, [8, 30, 20, 12, 12, 12, 11, 11, 13, 13, 14, 38, 42],
        url_cols=[13], num_cols=[1, 4, 5, 6, 7, 8, 9, 10]
    )

    # 5. Vision Decision Index 0.4
    ws_vis = wb.create_sheet(S["vision"])
    style_banner(
        ws_vis,
        f"{vis_lb['edition']} 视觉全榜（{vis_date} 快照，全量 {vis_lb['total_models']} 模型）" if zh else f"{vis_lb['edition']} Full Leaderboard ({vis_date} Snapshot, All {vis_lb['total_models']} Models)",
        "覆盖 CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Moderation 等多模态任务" if zh else "Covers CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE, Moderation & MMMU-Pro vision",
        11
    )
    vis_rows = [[
        v["rank"], v["name"], v["org"], v["full_score"], v["public_score"], v["private_score"],
        v["ece_pct"], v["ms_row"], v["params_label"], f"{v['kind']} | {v['base_model']}" + (f" ({v['caveat']})" if v["caveat"] else ""), v["url"]
    ] for v in vis_lb["rows"]]
    write_table(
        ws_vis, 4,
        ["排名", "模型名称", "机构", "Full 分数", "Public 分数", "Private 分数", "ECE (%↓)", "单行耗时(ms)", "参数量", "类型 / 底座 / 说明", "主源链接"] if zh else
        ["Rank", "Model Name", "Org", "Full Score", "Public Score", "Private Score", "ECE (%↓)", "ms / row", "Params", "Kind / Base / Caveat", "Primary URL"],
        vis_rows, [8, 30, 20, 12, 12, 12, 11, 13, 14, 44, 42],
        url_cols=[11], num_cols=[1, 4, 5, 6, 7, 8]
    )

    # 6. Hosted APIs
    ws_api = wb.create_sheet(S["apis"])
    style_banner(
        ws_api,
        f"商用托管决策模型 API 全景对照（{st['hosted_apis']} 项核心厂商/产品，截至 {snap_date} 核验）" if zh else f"Hosted Commercial Decision Model APIs Matrix ({st['hosted_apis']} Offerings, Verified {snap_date})",
        "主流厂商全面转向“仅按输入 Token 计费、输出免费”，但原语命名（noul vs predicate）与置信度语义存在细微差异" if zh else "All major hyperscalers converged on input-only billing ($0 output), while primitive names (noul vs predicate) and confidence semantics vary",
        12
    )
    api_rows = [[
        a["vendor"], a["model"], a["status_zh"] if zh else a["status"],
        a["input_price"], a["output_price"], a["context"], a["primitives"],
        a["modalities"], a["base_open"], a["latency_note"], f"{a['di_score']} [{a['evidence']}]", a["url"]
    ] for a in data["hosted_apis"]]
    write_table(
        ws_api, 4,
        ["厂商", "模型 / API", "发布状态", "输入定价", "输出定价", "上下文与并发", "决策原语", "支持模态", "底层与开放度", "延迟特性", "榜单成绩 [证据]", "官方文档链接"] if zh else
        ["Vendor", "Model / API", "Status", "Input Price", "Output Price", "Context / Scale", "Primitives", "Modalities", "Base / Openness", "Latency Profile", "Benchmark [Grade]", "Official Docs URL"],
        api_rows, [18, 28, 26, 20, 12, 22, 24, 22, 28, 28, 28, 42],
        url_cols=[12]
    )

    # 7. Open Models Deep
    ws_open = wb.create_sheet(S["open"])
    style_banner(
        ws_open,
        "前沿开源决策模型深度技术对照表（含本地源码 E1 审计与 2026-11/12 最新突破）" if zh else "Deep Technical Comparison of Frontier Open-Weight Decision Models (Local E1 Audits + Nov–Dec 2026 Releases)",
        "涵盖架构改造、读出头、训练配方、模态、许可协议、代表性基准成绩与关键限制" if zh else "Architectures, readout heads, training recipes, modalities, licenses, verified benchmarks, and critical caveats",
        13
    )
    open_rows = [[
        o["name"], o["org"], o["date"], o["family"], o["base"], o["params"],
        o["readout"], o["training"], o["modalities"], o["license"],
        o["benchmark"], f"[{o['evidence']}] " + (o["caveat_zh"] if zh else o["caveat_en"]), o["url"]
    ] for o in data["open_models"]]
    write_table(
        ws_open, 4,
        ["模型 / 家族", "机构 / 作者", "日期", "方法族", "基座模型", "参数规模", "读出与结构设计", "训练配方", "模态", "许可协议", "代表成绩", "证据与关键局限", "项目/权重链接"] if zh else
        ["Model / Family", "Org / Author", "Date", "Family", "Base Model", "Scale / Params", "Readout & Architecture", "Training Recipe", "Modalities", "License", "Representative Results", "Evidence & Caveats", "Primary URL"],
        open_rows, [26, 22, 14, 10, 26, 22, 34, 30, 18, 16, 36, 44, 40],
        url_cols=[13]
    )

    # 8. Inference Techniques
    ws_inf = wb.create_sheet(S["inf"])
    style_banner(
        ws_inf,
        f"免训练与推理侧决策技术汇总（{len(data['inference_techniques'])} 项公平基线、预填充扩展与拒答方法）" if zh else f"Training-Free & Inference-Time Decision Techniques ({len(data['inference_techniques'])} Baselines, Prefill Scaling & Abstention Methods)",
        "评估任何微调决策模型时，必须与同底座免训练选项读出做受控对比" if zh else "Any fine-tuned decision model must be benchmarked against same-backbone training-free option readouts",
        5
    )
    inf_rows = [[x["name"], x["family"], x["mechanism"], x["cost_caveat"], x["url"]] for x in data["inference_techniques"]]
    write_table(
        ws_inf, 4,
        ["技术名称", "方法族", "核心机制", "计算代价与局限", "源码/论文链接"] if zh else
        ["Technique", "Family", "Core Mechanism", "Compute Cost & Caveats", "Primary URL"],
        inf_rows, [26, 12, 48, 44, 44], url_cols=[5]
    )

    # 9. Papers Full
    ws_p = wb.create_sheet(S["papers"])
    latest_paper_date = data["papers"][-1]["date"]
    style_banner(
        ws_p,
        f"决策模型奠基与前沿论文全表（{len(data['papers'])} 篇，1950 – {latest_paper_date}）" if zh else f"Foundational & Frontier Decision Model Papers ({len(data['papers'])} Papers, 1950 – {latest_paper_date})",
        "覆盖理论奠基、RLCD/CORA/RLCDR/DM-PRM 训练、Jeva/Tree-Attn 架构、JevPTS 预填充扩展、安全对抗与机理审计" if zh else "Covers foundations, RLCD/CORA/RLCDR/DM-PRM training, Jeva/Tree-Attn architectures, JevPTS prefill scaling, security & mechanistic audits",
        7
    )
    p_rows = [[
        p["id"], p["date"], p["cat_zh"] if zh else p["category"], p["title"],
        p["authors"], p["arxiv"] + " — " + (p["finding_zh"] if zh else p["finding_en"]), p["url"]
    ] for p in data["papers"]]
    write_table(
        ws_p, 4,
        ["编号", "发布日期", "专题分类", "论文标题", "作者 / 出处", "arXiv 编号与核心结论", "原文链接"] if zh else
        ["ID", "Date", "Category", "Paper Title", "Authors / Venue", "Identifier & Core Finding", "Primary URL"],
        p_rows, [8, 13, 20, 40, 26, 56, 44], url_cols=[7]
    )

    # 10. Full Ecosystem (all items from awesome-decision-models)
    ws_e = wb.create_sheet(S["eco"])
    style_banner(
        ws_e,
        f"决策模型开源生态全量索引（{st['awesome_total']} 项 · awesome-decision-models {snap_date} 同步版）" if zh else f"Full Decision Model Ecosystem Directory ({st['awesome_total']} Items · awesome-decision-models {snap_date} Snapshot)",
        f"涵盖 Hosted APIs, Open Models, Inference Techniques, Runtimes, SDKs, Applications, Demos, Agent Tools, Benchmarks, Papers & Articles ({aw_src})" if zh else f"Complete index across Hosted APIs, Open Models, Runtimes, SDKs, Applications, Demos, Agent Tools, Benchmarks, Papers & Articles ({aw_src})",
        5
    )
    eco_rows = []
    idx_num = 1
    for sec in data["ecosystem_sections"]:
        for item in sec["items"]:
            cat = sec["section"] + (f" / {item['subsection']}" if item.get("subsection") else "")
            eco_rows.append([idx_num, cat, item["name"], item["desc"], item["url"]])
            idx_num += 1
    write_table(
        ws_e, 4,
        ["序号", "生态分类", "项目名称", "简介与功能", "项目链接"] if zh else
        ["#", "Category", "Project Name", "Description", "Primary URL"],
        eco_rows, [8, 30, 28, 62, 48], url_cols=[5], num_cols=[1]
    )

    # 11. Timeline
    ws_tl = wb.create_sheet(S["time"])
    style_banner(
        ws_tl,
        f"前沿决策模型发展时间轨迹（1950 – {snap_date}）" if zh else f"Evolution Timeline of Frontier Decision Models (1950 – {snap_date})",
        "从 Brier 评分与 REINFORCE 理论源头到 2026 年 9–12 月爆发式演进" if zh else "From Brier Score & REINFORCE foundations through the explosive Sep–Dec 2026 wave",
        6
    )
    tl_rows = [[
        t["date"], t["era"], t["lane"], t["title_zh"] if zh else t["title_en"],
        t["desc_zh"] if zh else t["desc_en"], t["url"]
    ] for t in data["timeline"]]
    write_table(
        ws_tl, 4,
        ["时间", "阶段", "泳道", "里程碑事件", "技术意义与实证影响", "参考链接"] if zh else
        ["Date", "Era", "Swimlane", "Milestone", "Technical Significance", "Primary URL"],
        tl_rows, [14, 20, 20, 34, 58, 44], url_cols=[6]
    )

    # 12. Trends 2026-2027
    ws_tr = wb.create_sheet(S["trends"])
    style_banner(
        ws_tr,
        "2026→2027 十二条核心前沿趋势与可证伪预测" if zh else "12 Evidence-Grounded Frontier Trends & Falsifiable Calls (2026 → 2027)",
        f"每条趋势均锚定截至 {snap_date} 的实证证据，并明确给出可证伪的检验条件" if zh else f"Every trend is anchored to empirical evidence through {snap_date} with an explicit falsification condition",
        4
    )
    tr_rows = [[
        t["id"], t["title_zh"] if zh else t["title_en"],
        t["evidence_zh"] if zh else t["evidence"],
        t["falsifier_zh"] if zh else t["falsifier_en"]
    ] for t in data["trends"]]
    write_table(
        ws_tr, 4,
        ["编号", "前沿趋势判断", f"截至 {snap_date} 实证依据", "可证伪检验条件（什么实验能推翻它）"] if zh else
        ["ID", "Frontier Trend Thesis", f"Empirical Evidence (As of {snap_date})", "Falsification Condition"],
        tr_rows, [8, 38, 52, 48]
    )

    out_name = "Decision_Prism_Landscape_ZH.xlsx" if zh else "Decision_Prism_Landscape_EN.xlsx"
    out_path = ROOT / "data" / out_name
    wb.save(out_path)
    print(f"Saved {out_path} ({out_path.stat().st_size:,} bytes, {len(wb.sheetnames)} sheets)")

def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    build_workbook(data, "en")
    build_workbook(data, "zh")

if __name__ == "__main__":
    main()
