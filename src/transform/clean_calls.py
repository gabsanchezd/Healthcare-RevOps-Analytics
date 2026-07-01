from pathlib import Path
import pandas as pd
import re

RAW_PATH = Path("data/source_systems/call_center/Inbound_Call_Log.csv")
OUTPUT_PATH = Path("data/processed/cleaned_calls.csv")
ERROR_PATH = Path("data/errors/call_quality_issues.csv")


def clean_phone(value):
    if pd.isna(value):
        return None

    digits = re.sub(r"\D", "", str(value))

    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]

    if len(digits) != 10:
        return None

    return digits


def clean_calls():
    df = pd.read_csv(RAW_PATH)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    if "call_date" in df.columns:
        df["call_date"] = pd.to_datetime(df["call_date"], errors="coerce")

    if "caller_phone" in df.columns:
        df["caller_phone_clean"] = df["caller_phone"].apply(clean_phone)

    if "duration_seconds" in df.columns:
        df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce").fillna(0)

    for col in ["answered_flag", "missed_flag", "booked_appointment_flag"]:
        if col in df.columns:
            df[col] = df[col].astype(bool)

    quality_issues = df[
        df["call_id"].isna() |
        df["call_date"].isna() |
        df["caller_phone_clean"].isna()
    ].copy()

    deduped = df.drop_duplicates(subset=["call_id"], keep="first")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    deduped.to_csv(OUTPUT_PATH, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned calls saved to {OUTPUT_PATH}")
    print(f"Rows before cleaning: {len(df):,}")
    print(f"Rows after deduplication: {len(deduped):,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_calls()