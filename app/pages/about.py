
import streamlit as st
from components.ui import hero

def show():
    hero("About Project", "AI-Powered Clinical Decision Support System for Patient Assessment and Personalized Therapy Recommendations")
    st.markdown("""
    <div class="content-card">
    <h3>Project Description</h3>
    <p>
    This system demonstrates how AI can support patient assessment and therapy planning using clinical NLP and patient similarity retrieval.
    It is designed as an educational decision support dashboard, not as a replacement for licensed medical professionals.
    </p>

    <h3>Main Objectives</h3>
    <ul>
        <li>Analyze patient symptoms and clinical notes.</li>
        <li>Retrieve similar patient cases.</li>
        <li>Estimate patient risk level.</li>
        <li>Suggest suitable clinical department.</li>
        <li>Generate personalized therapy recommendations.</li>
        <li>Create assessment reports.</li>
    </ul>

    <h3>Technology Stack</h3>
    <p>Python, Streamlit, Pandas, Scikit-Learn, TF-IDF, Nearest Neighbors, Plotly, ReportLab.</p>

    <h3>Disclaimer</h3>
    <p>This project is for educational and demonstration purposes only. It does not provide medical diagnosis or professional medical treatment advice.</p>
    </div>
    """, unsafe_allow_html=True)
