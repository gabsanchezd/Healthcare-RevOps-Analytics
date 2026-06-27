import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/marketing/google_ads.json")
OUTPUT_PATH = Path("data/processed/cleaned_marketing.csv")

def clean_marketing():
    df = pd.read_json(RAW_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    for col in ["spend", "impressions", "clicks", "leads"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    if "campaign_name" in df.columns:
        df["campaign_name"] = df["campaign_name"].str.strip().str.title()

    df = df.drop_duplicates()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Cleaned marketing saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    clean_marketing()