from pathlib import Path
import pandas as pd

GOOGLE_PATH = Path("data/source_systems/google_ads/Campaign_Performance_2025_2026.csv")
META_PATH = Path("data/source_systems/meta_ads/Campaign_Insights_2025_2026.csv")
BING_PATH = Path("data/source_systems/bing_ads/Campaign_Performance_2025_2026.csv")

OUTPUT_PATH = Path("data/processed/cleaned_marketing.csv")
ERROR_PATH = Path("data/errors/marketing_quality_issues.csv")


def clean_marketing():
    google = pd.read_csv(GOOGLE_PATH)
    meta = pd.read_csv(META_PATH)
    bing = pd.read_csv(BING_PATH)

    df = pd.concat([google, meta, bing], ignore_index=True)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    for col in ["spend", "impressions", "clicks", "leads"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    if "campaign_name" in df.columns:
        df["campaign_name"] = df["campaign_name"].astype(str).str.strip().str.title()
        df.loc[df["campaign_name"].isin(["None", "Nan", ""]), "campaign_name"] = None

    df["ctr"] = df["clicks"] / df["impressions"].replace(0, pd.NA)
    df["cpl"] = df["spend"] / df["leads"].replace(0, pd.NA)

    quality_issues = df[
        df["date"].isna() |
        df["campaign_name"].isna() |
        (df["spend"] < 0) |
        (df["impressions"] < 0) |
        (df["clicks"] < 0) |
        (df["leads"] < 0)
    ].copy()

    deduped = df.drop_duplicates()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ERROR_PATH.parent.mkdir(parents=True, exist_ok=True)

    deduped.to_csv(OUTPUT_PATH, index=False)
    quality_issues.to_csv(ERROR_PATH, index=False)

    print(f"Cleaned marketing saved to {OUTPUT_PATH}")
    print(f"Rows before cleaning: {len(df):,}")
    print(f"Rows after deduplication: {len(deduped):,}")
    print(f"Quality issues exported: {len(quality_issues):,}")


if __name__ == "__main__":
    clean_marketing()