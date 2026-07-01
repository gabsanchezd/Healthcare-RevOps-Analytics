from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/source_systems/billing_platform/Claims_Export_2026-06-01.json")
OUTPUT_PATH = Path("data/processed/cleaned_claims.csv")
ERROR_PATH = Path("data/errors/claim_quality_issues.csv")


PAYER_MAPPING = {
    "AETNA": "Aetna",
    "AETNA HEALTH": "Aetna",
    "AETNA PPO": "Aetna",
    "UHC": "UnitedHealthcare",
    "UNITED HEALTH CARE": "UnitedHealthcare",
    "UNITEDHEALTHCARE": "UnitedHealthcare",
    "UNITED HC": "UnitedHealthcare",
    "BCBS": "Blue Cross Blue Shield",
    "BLUE CROSS": "Blue Cross Blue Shield",
    "BLUECROSS": "Blue Cross Blue Shield",
    "BCBS NY": "Blue Cross Blue Shield",
    "MEDICARE NY": "Medicare",
    "CMS MEDICARE": "Medicare",
    "NY MEDICAID": "Medicaid",
    "MEDICAID MANAGED CARE": "Medicaid",
    "WC": "Workers Comp",
    "WORKERS COMPENSATION": "Workers Comp",
    "NF": "No Fault",
    "NO-FAULT": "No Fault",
    "CIGNA HEALTH": "Cigna",
    "CIGNA PPO": "Cigna",
    "ANTHEM BCBS": "Anthem",
    "ANTHEM BLUE CROSS": "Anthem",
}


def normalize_payer(value):
    if pd.isna(value):
        return None

    raw = str(value).strip().upper()
    return PAYER_MAPPING.get(raw, str(value).strip().title())


def clean_claims():
    df = pd.read_json(RAW_PATH)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    for col in ["dos", "submission_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in ["charge_amount", "allowed_amount"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    for col in ["claim_status", "denial_reason", "cpt_code"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    if "payer_name_raw" in df.columns:
        df["payer_name_standardized"] = df["payer_name_raw"].apply(normalize_payer)

    df["days_to_submit"] = (df["submission_date"] - df["dos"]).dt.days

    quality_issues = df[
        df["claim_id"].isna() |
        df["patient_id"].isna() |
        df["provider_id"].isna() |
        df["dos"].isna() |
        df["submission_date"].isna() |
        (df["charge_amount"] <= 0) |
        (df["allowed_amount"] <= 0)
    ].copy()

    deduped = df.drop_duplicates(subset=["claim_id"], keep="first")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    deduped.to_csv(OUTPUT_PATH, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned claims saved to {OUTPUT_PATH}")
    print(f"Rows before cleaning: {len(df):,}")
    print(f"Rows after deduplication: {len(deduped):,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_claims()