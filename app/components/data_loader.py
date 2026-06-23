
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = ROOT / "data" / "raw" / "pmc_patients_sample.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "processed_patients.csv"

def load_data():
    if PROCESSED_PATH.exists():
        return pd.read_csv(PROCESSED_PATH)
    return pd.read_csv(RAW_PATH)

def load_history():
    path = ROOT / "data" / "reports" / "assessment_history.csv"
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame(columns=["patient_input", "risk_level", "recommended_department", "therapy_recommendation", "similarity_score"])
