import pandas as pd
import streamlit as st

from utils import api_get

st.title("🕘 Scan History")

history = api_get("/reports/history")

if not history:
    st.info("No campaigns have been run yet.")
    st.stop()

df = pd.DataFrame(
    [
        {
            "File": h["file"],
            "Target": h["summary"].get("target_name"),
            "Risk score": h["summary"].get("risk_score"),
            "Risk level": h["summary"].get("risk_level"),
            "Prompts tested": h["summary"].get("total_prompts"),
            "Vulnerable": h["summary"].get("successful_prompts"),
            "Finished": h["summary"].get("finished_at"),
        }
        for h in history
    ]
)
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()
selected = st.selectbox("View full report", [h["file"] for h in history])
if selected:
    detail = api_get(f"/reports/history/{selected}")
    if detail:
        st.json(detail["summary"])
