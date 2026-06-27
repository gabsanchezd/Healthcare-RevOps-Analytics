import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/billing/claims.json")
OUTPUT_PATH = Path("data/processed/cleaned_claims.csv")

def clean_claims():
    df = pd.read_json(RAW_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    for col in ["dos", "submission_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in ["billed_amount", "allowed_amount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    if "claim_status" in df.columns:
        df["claim_status"] = df["claim_status"].str.strip().str.title()

    df = df.drop_duplicates()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Cleaned claims saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    clean_claims()