# ============================================================
#  Dataset Quality Audit Tool
#  Author: sapanagc
#  Purpose: Audit datasets for quality before data licensing
# ============================================================

import pandas as pd
from io import StringIO

# ── Load Data ────────────────────────────────────────────────
# In real workflows, replace StringIO with pd.read_csv("your_file.csv")

csv_data = """paper_id,title,source,license_type,word_count
201,Transformers Explained,ArXiv,CC-BY,3200
202,Reinforcement Learning,DeepMind Blog,CC-BY-NC,1500
203,Computer Vision Today,ArXiv,,2800
204,Transformers Explained,ArXiv,CC-BY,3200
205,NLP Benchmarks,MIT Review,CC-BY,900
202,Ethics in ML,OpenAI Blog,CC-BY,1100
206,Diffusion Models,,CC-BY-SA,450"""

df = pd.read_csv(StringIO(csv_data))

# ── Step 1: Inspect the Data ─────────────────────────────────
print("=" * 50)
print("  STEP 1: DATA INSPECTION")
print("=" * 50)
print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns\n")
print(df.head())

# ── Step 2: Check Missing Values ─────────────────────────────
print("\n" + "=" * 50)
print("  STEP 2: MISSING VALUES")
print("=" * 50)
print(df.isnull().sum())

# ── Step 3: Check Duplicates ─────────────────────────────────
print("\n" + "=" * 50)
print("  STEP 3: DUPLICATES")
print("=" * 50)
print(f"Duplicate paper_ids: {df.duplicated(subset=['paper_id']).sum()}")

# ── Step 4: Filter Problem Rows ───────────────────────────────
print("\n" + "=" * 50)
print("  STEP 4: PROBLEM ROWS")
print("=" * 50)

# Rows with missing license_type
missing_license = df[df["license_type"].isnull()]
print(f"\nMissing license_type ({len(missing_license)} rows):")
print(missing_license)

# Rows with missing source
missing_source = df[df["source"].isnull()]
print(f"\nMissing source ({len(missing_source)} rows):")
print(missing_source)

# Articles with low word count (under 500)
low_wordcount = df[df["word_count"] < 500]
print(f"\nLow word count under 500 ({len(low_wordcount)} rows):")
print(low_wordcount)

# ── Step 5: Export Audit Report ───────────────────────────────
print("\n" + "=" * 50)
print("  STEP 5: EXPORT REPORT")
print("=" * 50)

# Tag each row with its issues
def find_issues(row):
    issues = []
    if pd.isnull(row["license_type"]):
        issues.append("missing license")
    if pd.isnull(row["source"]):
        issues.append("missing source")
    if row["word_count"] < 500:
        issues.append("low word count")
    return ", ".join(issues) if issues else "none"

df["audit_issues"] = df.apply(find_issues, axis=1)
df["audit_status"] = df["audit_issues"].apply(lambda x: "FAIL" if x != "none" else "PASS")

df.to_csv("audit_report.csv", index=False)
print("\nAudit report saved to audit_report.csv")
print(df[["paper_id", "title", "audit_issues", "audit_status"]])
print("\n✅ Audit complete!")
