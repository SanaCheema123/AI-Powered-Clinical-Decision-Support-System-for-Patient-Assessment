
import streamlit as st
from pathlib import Path
import sys, pandas as pd
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero, metric_card
from recommendation_engine import generate_recommendation
from report_generator import generate_pdf_report

def show():
    hero("Patient Assessment", "Enter patient details to generate AI-assisted clinical decision support outputs.")

    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Patient Age", min_value=1, max_value=100, value=45)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    with col2:
        symptoms = st.text_area("Symptoms", value="fatigue, dizziness, shortness of breath")
        notes = st.text_area("Clinical Notes", value="Patient reports symptoms for several days with moderate functional impact.")

    if st.button("Generate Clinical Assessment"):
        result = generate_recommendation(age, gender, symptoms, notes)

        c1, c2, c3, c4 = st.columns(4)
        with c1: metric_card("Risk Level", result["risk_level"], "⚠️")
        with c2: metric_card("Likely Condition", result["predicted_condition"], "🧬")
        with c3: metric_card("Department", result["recommended_department"], "🏥")
        with c4: metric_card("Similarity", f'{result["similarity_score"]*100:.1f}%', "🔎")

        st.markdown("### Therapy Recommendation")
        st.success(result["therapy_recommendation"])

        st.markdown("### Similar Patient Cases")
        st.dataframe(result["similar_cases"][["patient_id","age","gender","condition","department","risk_level","similarity_score"]], use_container_width=True, hide_index=True)

        history_path = ROOT / "data" / "reports" / "assessment_history.csv"
        history_path.parent.mkdir(parents=True, exist_ok=True)
        row = pd.DataFrame([{
            "patient_input": symptoms,
            "risk_level": result["risk_level"],
            "recommended_department": result["recommended_department"],
            "therapy_recommendation": result["therapy_recommendation"],
            "similarity_score": result["similarity_score"]
        }])
        if history_path.exists():
            old = pd.read_csv(history_path)
            row = pd.concat([old, row], ignore_index=True)
        row.to_csv(history_path, index=False)

        pdf = generate_pdf_report("clinical_assessment_report.pdf", result)
        st.download_button("Download PDF Report", pdf.read_bytes(), "clinical_assessment_report.pdf", "application/pdf")
