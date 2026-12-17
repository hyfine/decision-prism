# Decision Prism — Update Schema & Audit Checklist

## 1. Canonical Taxonomy (`F1`–`F8`) & Evidence Grades

- **`family` codes (`F1`–`F8`):**
  - `F1`: Option-Token & Text-Likelihood Readout (`候选 Token 与文本似然读出`)
  - `F2`: Bidirectional Encoder & Dynamic Label Scorer (`双向编码器与动态标签打分器`)
  - `F3`: Pointer, Fixed-Code & Independent Option-Memory Heads (`Pointer、固定槽位与独立候选记忆头`)
  - `F4`: Attention Mask Surgery: Shared-Prefix Tree & Partial Non-Causal (`注意力掩码改造`)
  - `F5`: Proper-Scoring Training, RLCD, CORA & Contrastive Curation (`严格适当评分、RLCD 与 CORA`)
  - `F6`: Post-Hoc Calibration, Permutation Debiasing & Ensembles (`后置校准、置换去偏与集成`)
  - `F7`: Adaptive Compute, Prefill-Time Scaling & System 1.5 Escalation (`自适应算力、预填充扩展与 System 1.5`)
  - `F8`: Cost-Sensitive Selective Decisions, Multimodal & Control Systems (`选择性决策、全模态与控制面`)
- **`evidence` grades:** `E1`, `E2`, `E3`, `H`, `U` (and combinations such as `E1/E2/E3`, `E2/E3`, `E2/U`).

## 2. Curated Entry Schemas (`scripts/build_data.py`)

### Paper (`papers`)
```python
{
    "id": "P49",  # auto-renumbered chronologically by build_data.py
    "date": "2026-12-20",  # YYYY-MM-DD from arXiv citation_date
    "category": "Calibration & Measurement",
    "cat_zh": "校准与测量",
    "title": "Exact Paper Title from Primary Source",
    "authors": "First Author et al.",
    "arxiv": "arXiv:2612.xxxxx",
    "finding_en": "Concise evidence-grounded English finding with exact metrics.",
    "finding_zh": "简洁精准的中文核心结论与实测指标。",
    "url": "https://arxiv.org/abs/2612.xxxxx"
}
```

### Deep Open Model (`open_models`)
```python
{
    "name": "Model Name (Scale)",
    "org": "Organization / Lab",
    "date": "2026-12-20",
    "family": "F3",
    "base": "Exact Base Backbone",
    "params": "Served/Total Params",
    "readout": "Exact Readout Head & Attention Topology",
    "training": "Verified Training Objective & Data",
    "modalities": "Text / Image / Audio / Video",
    "license": "SPDX License (e.g. Apache-2.0, MIT, OpenMDW-1.1)",
    "benchmark": "Pinned DI 0.4.1 / Vision 0.4 / AA v2.1 score, ECE & latency",
    "evidence": "E2/E3",
    "caveat_en": "Honest engineering limitation, license note, or calibration warning.",
    "caveat_zh": "客观工程局限、许可提示或校准警示。",
    "url": "https://huggingface.co/org/repo"
}
```

### Hosted Commercial API (`hosted_apis`)
```python
{
    "vendor": "Vendor Name",
    "model": "Model / API Name",
    "status": "GA / Beta + Launch Date",
    "status_zh": "中文发布状态",
    "input_price": "$X.XX / 1M tok",
    "output_price": "Free ($0)",
    "context": "Context window / questions per call",
    "primitives": "noul / choice / score / locate",
    "modalities": "Text, JSON, Image, Audio, Video, PDF",
    "base_open": "Closed or Open Weights + License",
    "latency_note": "Verified latency profile",
    "di_score": "Pinned independent benchmark score",
    "evidence": "E2/E3",
    "url": "https://official-docs-url"
}
```

## 3. Synchronized Snapshot Date Locations

Every file below is checked automatically by `scripts/validate.py` against `data/prism_data.json -> meta.snapshot_date`:

1. `scripts/build_data.py` → `SNAPSHOT_DATE = "YYYY-MM-DD"` (regenerates `data/prism_data.json`, both `.xlsx` workbooks, and stamped `.svg` plates)
2. `CITATION.cff` → `version: "YYYY.MM.DD"` & `date-released: "YYYY-MM-DD"`
3. `EVIDENCE.md` → `**Snapshot Date:**` & pinned upstream commit table
4. `CHANGELOG.md` → new `## [YYYY.MM.DD] — YYYY-MM-DD` section at top
5. `index.html` → static fallback kicker/captions/footer
6. `README.md` & `README.zh-CN.md` → Snapshot badge + Section 2 frontier snapshot
7. `docs/guide.en.md`, `docs/guide.zh-CN.md`, `docs/trends-2026-2027.en.md`, `docs/trends-2026-2027.zh-CN.md`

## 4. Verification Commands (All Must Exit 0)

```bash
# Optional live refresh first:
python3 scripts/fetch_upstream.py

# Deterministic full rebuild + validation:
python3 scripts/build_all.py

# JavaScript syntax check:
node --check assets/app.js
```
