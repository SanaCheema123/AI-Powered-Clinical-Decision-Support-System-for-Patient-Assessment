
from pathlib import Path
import joblib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_PATH = ROOT / "data" / "processed" / "processed_patients.csv"
MODEL_DIR = ROOT / "models"

def load_assets():
    if not (MODEL_DIR / "clinical_tfidf_vectorizer.pkl").exists():
        from train_model import train
        train()
    df = pd.read_csv(PROCESSED_PATH)
    vectorizer = joblib.load(MODEL_DIR / "clinical_tfidf_vectorizer.pkl")
    model = joblib.load(MODEL_DIR / "patient_similarity_model.pkl")
    return df, vectorizer, model

def assess_risk(age, symptom_text):
    text = symptom_text.lower()
    high_terms = ["chest pain", "shortness of breath", "severe", "swelling", "reduced urine", "suicidal", "unconscious"]
    moderate_terms = ["fatigue", "dizziness", "wheezing", "sleep disturbance", "joint pain", "nausea"]
    score = 0
    if age >= 65:
        score += 2
    if any(t in text for t in high_terms):
        score += 3
    if any(t in text for t in moderate_terms):
        score += 1
    if score >= 3:
        return "High"
    if score >= 1:
        return "Moderate"
    return "Low"

def find_similar_cases(patient_text, top_k=5):
    df, vectorizer, model = load_assets()
    q = vectorizer.transform([patient_text])
    distances, indices = model.kneighbors(q, n_neighbors=top_k)
    results = df.iloc[indices[0]].copy()
    results["similarity_score"] = (1 - distances[0]).round(3)
    return results

def generate_recommendation(age, gender, symptoms, notes):
    patient_text = f"{age} year old {gender} patient with symptoms {symptoms}. Clinical notes: {notes}"
    similar = find_similar_cases(patient_text, top_k=5)
    top = similar.iloc[0]
    risk = assess_risk(age, symptoms + " " + notes)
    return {
        "risk_level": risk,
        "predicted_condition": top["condition"],
        "recommended_department": top["department"],
        "therapy_recommendation": top["therapy_recommendation"],
        "similarity_score": float(top["similarity_score"]),
        "similar_cases": similar
    }
