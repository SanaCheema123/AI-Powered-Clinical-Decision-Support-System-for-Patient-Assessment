
import streamlit as st
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "src"))

from components.ui import hero
from recommendation_engine import find_similar_cases

def show():
    hero("Similar Patient Search", "Retrieve clinically similar cases using TF-IDF and cosine similarity.")
    query = st.text_area("Enter patient summary", value="older patient with dizziness, fatigue, high blood pressure and shortness of breath")
    top_k = st.slider("Number of similar cases", 3, 10, 5)

    if st.button("Find Similar Cases"):
        results = find_similar_cases(query, top_k=top_k)
        st.dataframe(
            results[["patient_id","age","gender","condition","department","symptoms","risk_level","similarity_score"]],
            use_container_width=True,
            hide_index=True
        )
