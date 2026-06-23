
import streamlit as st
from pathlib import Path
from components.ui import hero
from components.data_loader import load_history

ROOT = Path(__file__).resolve().parents[2]

def show():
    hero("Reports", "Download patient assessment history and generated clinical reports.")
    hist = load_history()
    st.markdown("### Assessment History")
    st.dataframe(hist, use_container_width=True, hide_index=True)
    st.download_button("Download Assessment History CSV", hist.to_csv(index=False), "assessment_history.csv", "text/csv")

    reports_dir = ROOT / "outputs" / "reports"
    st.markdown("### Generated PDF Reports")
    for file in sorted(reports_dir.glob("*.pdf")):
        st.download_button(f"Download {file.name}", file.read_bytes(), file.name, "application/pdf")
