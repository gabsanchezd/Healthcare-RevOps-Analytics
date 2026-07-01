from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/source_systems/idr_tracking/IDR_Tracking_Report_2026-06-01.xlsx")
OUTPUT_PATH = Path("data/processed/cleaned_idr_tracking.csv")
ERROR_PATH = Path("data/errors/idr_quality_issues.csv")


def clean_idr():
    df = pd.read_excel(RAW_PATH)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    for col in ["date_submitted", "determination_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    money_cols = [
        "additional_owed",
        "additional_collected",
        "outstanding_balance",
        "insurance_offer_amount",
        "idr_offer_amount"
    ]

    for col in money_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    if "idr_status" in df.columns:
        df["idr_status"] = df["idr_status"].astype(str).str.strip().str.title()

    df["calculated_outstanding_balance"] = (
        df["additional_owed"] - df["additional_collected"]
    )

    df["determination_days"] = (
        df["determination_date"] - df["date_submitted"]
    ).dt.days

    quality_issues = df[
        df["idr_id"].isna() |
        df["claim_id"].isna() |
        df["date_submitted"].isna() |
        (df["additional_owed"] < 0) |
        (df["additional_collected"] < 0)
    ].copy()

    deduped = df.drop_duplicates(subset=["idr_id"], keep="first")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    deduped.to_csv(OUTPUT_PATH, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned IDR tracking saved to {OUTPUT_PATH}")
    print(f"Rows before cleaning: {len(df):,}")
    print(f"Rows after deduplication: {len(deduped):,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_idr()