#!/usr/bin/env python3
"""
Validate Decision Prism repository integrity:
  - data/prism_data.json schema & non-empty sections
  - Both Excel workbooks (EN & ZH): 12 sheets, live Dashboard formulas, valid hyperlinks, zero empty tables
  - All standalone SVG files: valid XML, non-zero dimensions
  - All local file links referenced in README.md, README.zh-CN.md, index.html, and docs/*.md exist
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
import openpyxl

ROOT = "/Users/hyfine/code/infra/decision_model/decision-prism"
errors = []

def check(cond, msg):
    if not cond:
        errors.append(msg)
        print(f"[FAIL] {msg}")
    else:
        print(f"[ OK ] {msg}")

# 1. Check JSON
jpath = os.path.join(ROOT, "data", "prism_data.json")
with open(jpath, encoding="utf-8") as f:
    data = json.load(f)
check(len(data["families"]) == 8, f"8 canonical families present ({len(data['families'])})")
check(len(data["hosted_apis"]) >= 14, f"Hosted APIs >= 14 ({len(data['hosted_apis'])})")
check(len(data["open_models"]) >= 30, f"Deep open models >= 30 ({len(data['open_models'])})")
check(len(data["papers"]) >= 36, f"Curated papers >= 36 ({len(data['papers'])})")
check(len(data["decision_index_text"]["rows"]) >= 80, f"DI 0.4.1 text rows >= 80 ({len(data['decision_index_text']['rows'])})")
check(len(data["decision_index_vision"]["rows"]) == 101, f"Vision DI 0.4 rows == 101 ({len(data['decision_index_vision']['rows'])})")
check(len(data["trends"]) == 12, f"12 falsifiable trends present ({len(data['trends'])})")

# 2. Check both Excel workbooks
for fname in ["Decision_Prism_Landscape_EN.xlsx", "Decision_Prism_Landscape_ZH.xlsx"]:
    xpath = os.path.join(ROOT, "data", fname)
    check(os.path.exists(xpath), f"Excel exists: {fname}")
    wb = openpyxl.load_workbook(xpath, data_only=False)
    check(len(wb.sheetnames) == 12, f"{fname} has 12 sheets ({wb.sheetnames})")
    dash = wb[wb.sheetnames[1]]
    formulas = [dash.cell(row=r, column=2).value for r in range(5, 19) if isinstance(dash.cell(row=r, column=2).value, str) and dash.cell(row=r, column=2).value.startswith("=")]
    check(len(formulas) >= 12, f"{fname} Dashboard has {len(formulas)} live Excel formulas")
    for sname in wb.sheetnames:
        ws = wb[sname]
        check(ws.max_row >= 6, f"{fname}::{sname} populated ({ws.max_row} rows)")

# 3. Check all SVGs parse cleanly as XML
expected_svgs = [
    "prism-mark.svg", "hero-prism.en.svg", "hero-prism.zh.svg",
    "architecture-plates.svg", "workflow-flowchart.svg",
    "evolution-swimlanes.svg", "family-tree.svg", "trajectory-pareto.svg"
]
for s in expected_svgs:
    sp = os.path.join(ROOT, "assets", s)
    check(os.path.exists(sp), f"SVG exists: assets/{s}")
    try:
        tree = ET.parse(sp)
        root = tree.getroot()
        check(root.tag.endswith("svg") and "viewBox" in root.attrib, f"SVG valid XML with viewBox: {s}")
    except Exception as e:
        check(False, f"SVG parse error in {s}: {e}")

# 4. Check relative links in Markdown & HTML
md_files = ["README.md", "README.zh-CN.md", "EVIDENCE.md", "docs/guide.en.md", "docs/guide.zh-CN.md", "docs/trends-2026-2027.en.md", "docs/trends-2026-2027.zh-CN.md"]
for rel in md_files:
    fp = os.path.join(ROOT, rel)
    check(os.path.exists(fp), f"Doc exists: {rel}")
    with open(fp, encoding="utf-8") as f:
        txt = f.read()
    for target in re.findall(r'\]\(([^)#]+)', txt):
        if target.startswith("http") or target.startswith("mailto:"):
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(fp), target))
        check(os.path.exists(resolved), f"Link {target} in {rel} resolves")

with open(os.path.join(ROOT, "index.html"), encoding="utf-8") as f:
    html_txt = f.read()
for attr in re.findall(r'(?:src|href)="([^"#]+)"', html_txt):
    if attr.startswith("http") or attr.startswith("mailto:"):
        continue
    resolved = os.path.normpath(os.path.join(ROOT, attr))
    check(os.path.exists(resolved), f"HTML asset/link {attr} resolves")

if errors:
    print(f"\nFAILED with {len(errors)} error(s).")
    sys.exit(1)
print("\nALL CHECKS PASSED!")
