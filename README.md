# 📊 Dataset Quality Audit Tool

A Python tool for auditing dataset quality in data licensing workflows. Built to evaluate incoming datasets from vendors before approving them for use in AI training pipelines.

---

## 🔍 What It Does

When a data vendor submits a dataset for licensing, this tool automatically:

- **Inspects** the dataset — shape, structure, and data types
- **Checks completeness** — identifies missing values per column
- **Checks uniqueness** — detects duplicate records by ID
- **Filters problem rows** — flags missing licenses, missing sources, and low word counts
- **Exports an audit report** — CSV with each row tagged as PASS or FAIL with specific issue descriptions

---

## 🚨 Why This Matters

In data licensing, quality issues have real consequences:

| Issue | Risk |
|---|---|
| Missing `license_type` | Legal — you don't know if you're allowed to use the content |
| Missing `source` | Provenance — you can't verify where the content came from |
| Duplicate records | Financial — paying for the same content twice |
| Low word count | Quality — content too short to be valuable for AI training |

---

## 🛠️ Tech Stack

- Python 3
- pandas

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/sapanagc/data-licensing-audit.git
cd data-licensing-audit
```

**2. Install dependencies**
```bash
pip install pandas
```

**3. Run the audit**
```bash
python dataset_quality_audit.py
```

**4. Check the output**

The script prints a full audit report to the console and saves `audit_report.csv` with columns:
- `audit_issues` — specific problems found (e.g. "missing license, low word count")
- `audit_status` — PASS or FAIL

---

## 📋 Sample Output

```
==================================================
  STEP 1: DATA INSPECTION
==================================================
Shape: 7 rows, 5 columns

==================================================
  STEP 2: MISSING VALUES
==================================================
paper_id        0
title           0
source          1
license_type    1
word_count      0

==================================================
  STEP 3: DUPLICATES
==================================================
Duplicate paper_ids: 2

==================================================
  STEP 4: PROBLEM ROWS
==================================================
Missing license_type (1 rows)
Missing source (1 rows)
Low word count under 500 (1 rows)

   paper_id            title        audit_issues  audit_status
0       201  Transformers ...                none          PASS
1       202  Reinforcement...                none          PASS
2       203  Computer Vis... missing license                FAIL
...
```

---

## 📁 Files

| File | Description |
|---|---|
| `dataset_quality_audit.py` | Main audit script |
| `audit_report.csv` | Generated audit report (created on run) |
| `README.md` | This file |

---

## 🗺️ Roadmap

- [ ] Add date format validation
- [ ] Add configurable quality thresholds
- [ ] Add overall quality score (0-100)
- [ ] Add data visualization of audit results
- [ ] Support Excel file input

---

## 👤 Author

**sapanagc** — Aspiring Data Licensing Analyst  
Learning Python · Pandas · SQL for AI data licensing roles
