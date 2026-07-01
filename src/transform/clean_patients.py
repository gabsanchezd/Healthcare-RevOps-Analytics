import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/source_systems/ehr/patients.json")
OUTPUT_PATH = Path("data/processed/cleaned_patients.csv")

def clean_patients():
    df = pd.read_json(RAW_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    if "first_name" in df.columns:
        df["first_name"] = df["first_name"].str.strip().str.title()

    if "last_name" in df.columns:
        df["last_name"] = df["last_name"].str.strip().str.title()

    if "phone" in df.columns:
        df["phone"] = (
            df["phone"]
            .astype(str)
            .str.replace(r"\D", "", regex=True)
        )

    df = df.drop_duplicates()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Cleaned patients saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    clean_patients()
