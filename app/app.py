
import streamlit as st
from pathlib import Path
from pages import dashboard, patient_assessment, similar_cases, therapy_recommendation, analytics, reports, about

st.set_page_config(
    page_title="ClinicalAI Assist",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

css_path = Path(__file__).parent / "assets" / "style.css"
with open(css_path, "r", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

PAGES = {
    "Dashboard": dashboard.show,
    "Patient Assessment": patient_assessment.show,
    "Similar Cases": similar_cases.show,
    "Therapy Recommendation": therapy_recommendation.show,
    "Analytics": analytics.show,
    "Reports": reports.show,
    "About Project": about.show,
}

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <h2>🩺 ClinicalAI Assist</h2>
        <p>Patient assessment and therapy recommendation dashboard</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div class='nav-title'>Navigation</div>", unsafe_allow_html=True)
    selected = st.radio("", list(PAGES.keys()), label_visibility="collapsed")
    st.markdown("""
    <div class="sidebar-tip">
        Educational AI clinical decision support system using patient similarity retrieval and NLP.
    </div>
    """, unsafe_allow_html=True)

PAGES[selected]()
