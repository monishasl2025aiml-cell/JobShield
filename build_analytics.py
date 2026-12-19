"""Run once from JobShield after downloading the original Kaggle CSV."""
from pathlib import Path
import json
import pandas as pd

root = Path(__file__).resolve().parent
source = root / "dataset" / "fake_job_postings.csv"
target = root / "assets" / "analytics.json"
df = pd.read_csv(source, usecols=["title", "employment_type", "fraudulent"])
if df.empty or not df.fraudulent.isin([0, 1]).all():
    raise ValueError("Expected a nonempty dataset with binary fraudulent labels.")
df["employment_type"] = df.employment_type.fillna("Unspecified").str.strip().replace("", "Unspecified")
group = df.groupby("employment_type").fraudulent.agg(["size", "sum"])
summary = {
    "total": len(df),
    "fraud": int(df.fraudulent.sum()),
    "titles": {str(k): int(v) for k,v in df.title.str.strip().value_counts().head(10).items() if v >= 5},
    "employment": [{"Type": k, "Total": int(r["size"]), "Fraud": int(r["sum"])}
                   for k,r in group.iterrows()]
}
assert sum(r["Total"] for r in summary["employment"]) == summary["total"]
assert sum(r["Fraud"] for r in summary["employment"]) == summary["fraud"]
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Saved {target.name} | {len(df):,} jobs | {summary['fraud']:,} fraudulent")
