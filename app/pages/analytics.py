
import streamlit as st
import plotly.express as px
from components.ui import hero
from components.data_loader import load_data, load_history

def show():
    hero("Clinical Analytics", "Analyze patient demographics, conditions, risk levels, and assessment history.")
    df = load_data()
    hist = load_history()

    c1, c2 = st.columns(2)
    with c1:
        fig = px.histogram(df, x="age", color="risk_level", title="Age and Risk Distribution")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.bar(df["department"].value_counts().reset_index(), x="department", y="count", title="Department Distribution")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Assessment History")
    st.dataframe(hist, use_container_width=True, hide_index=True)
