
from pathlib import Path
import pandas as pd
import re

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "pmc_patients_sample.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "processed_patients.csv"

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s,.-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def preprocess():
    df = pd.read_csv(RAW_PATH)
    df = df.drop_duplicates()
    df = df.fillna("Unknown")
    df["combined_text"] = (
        df["condition"].astype(str) + " " +
        df["symptoms"].astype(str) + " " +
        df["clinical_summary"].astype(str) + " " +
        df["therapy_recommendation"].astype(str)
    ).apply(clean_text)
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)
    print(f"Processed dataset saved: {PROCESSED_PATH}")
    return df

if __name__ == "__main__":
    preprocess()
