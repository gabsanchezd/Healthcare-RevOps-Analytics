import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/ehr/appointments.json")
OUTPUT_PATH = Path("data/processed/cleaned_appointments.csv")

def clean_appointments():
    df = pd.read_json(RAW_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    for col in ["appointment_date", "scheduled_date", "cancelled_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    if "appointment_status" in df.columns:
        df["appointment_status"] = df["appointment_status"].str.strip().str.title()

    df = df.drop_duplicates()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Cleaned appointments saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    clean_appointments()