
import streamlit as st
from components.ui import hero
from components.data_loader import load_data

def show():
    hero("Therapy Recommendation Library", "Explore condition-wise therapy guidance from the patient case dataset.")
    df = load_data()
    condition = st.selectbox("Select Condition", sorted(df["condition"].unique()))
    subset = df[df["condition"] == condition]

    st.markdown("### Recommended Therapy Plan")
    therapy = subset["therapy_recommendation"].mode().iloc[0]
    dept = subset["department"].mode().iloc[0]
    risk = subset["risk_level"].mode().iloc[0]

    st.info(f"Department: {dept}")
    st.warning(f"Common Risk Level: {risk}")
    st.success(therapy)

    st.markdown("### Example Cases")
    st.dataframe(subset[["patient_id","age","gender","symptoms","clinical_summary","risk_level"]].head(10), use_container_width=True, hide_index=True)
