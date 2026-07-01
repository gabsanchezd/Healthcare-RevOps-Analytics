from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/source_systems/billing_platform/Payment_Posting_Export_2026-06-01.json")
OUTPUT_PATH = Path("data/processed/cleaned_payments.csv")
ERROR_PATH = Path("data/errors/payment_quality_issues.csv")


def clean_payments():
    df = pd.read_json(RAW_PATH)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    for col in ["payment_date", "deposit_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    money_cols = [
        "insurance_payment",
        "patient_payment",
        "adjustment_amount",
        "writeoff_amount"
    ]

    for col in money_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    df["total_payment"] = df["insurance_payment"] + df["patient_payment"]

    df["is_reversal"] = df["insurance_payment"] < 0
    df["is_orphan_payment"] = df["claim_id"].astype(str).str.startswith("MISSING")

    quality_issues = df[
        df["payment_id"].isna() |
        df["claim_id"].isna() |
        df["payment_date"].isna() |
        df["deposit_date"].isna()
    ].copy()

    deduped = df.drop_duplicates(subset=["payment_id"], keep="first")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    deduped.to_csv(OUTPUT_PATH, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned payments saved to {OUTPUT_PATH}")
    print(f"Rows before cleaning: {len(df):,}")
    print(f"Rows after deduplication: {len(deduped):,}")
    print(f"Reversals found: {deduped['is_reversal'].sum():,}")
    print(f"Orphan payments found: {deduped['is_orphan_payment'].sum():,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_payments()