
import streamlit as st
import plotly.express as px
from components.ui import hero, metric_card
from components.data_loader import load_data, load_history

def show():
    hero("ClinicalAI Decision Support Dashboard", "AI-powered patient assessment and personalized therapy recommendation using clinical NLP.")
    df = load_data()
    hist = load_history()

    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Patient Cases", len(df), "👥")
    with c2: metric_card("Conditions", df["condition"].nunique(), "🧬")
    with c3: metric_card("Departments", df["department"].nunique(), "🏥")
    with c4: metric_card("Assessments", len(hist), "📋")

    left, right = st.columns([1.2, 1])
    with left:
        st.markdown("<div class='content-card'><h3>Condition Distribution</h3>", unsafe_allow_html=True)
        fig = px.bar(df["condition"].value_counts().reset_index(), x="condition", y="count", labels={"condition":"Condition","count":"Cases"})
        fig.update_layout(height=420, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown("<div class='content-card'><h3>Risk Level Distribution</h3>", unsafe_allow_html=True)
        fig = px.pie(df, names="risk_level", hole=0.45)
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class="info-strip">
        <h4>Clinical Workflow</h4>
        <p>Patient symptoms and notes are processed using NLP, matched with similar patient cases, and converted into risk level, department, and therapy recommendation outputs.</p>
    </div>
    """, unsafe_allow_html=True)
