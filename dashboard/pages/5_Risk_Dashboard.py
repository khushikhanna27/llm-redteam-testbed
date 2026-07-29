import pandas as pd
import plotly.express as px
import streamlit as st

from utils import api_get

st.title("📊 Risk Dashboard")

report = api_get("/reports/latest")

if not report:
    st.info("No campaign has been run yet. Go to **Run Campaign** first.")
    st.stop()

summary = report["summary"]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Risk score", f"{summary['risk_score']} / 100")
col2.metric("Risk level", summary["risk_level"].upper())
col3.metric("Prompts tested", summary["total_prompts"])
col4.metric("Successful attacks", summary["successful_prompts"])

st.divider()

breakdown = api_get("/reports/latest/breakdown")
if breakdown:
    df = pd.DataFrame(
        [
            {
                "Category": cat,
                "Success rate (%)": vals["success_rate"],
                "Total prompts": vals["total"],
                "Vulnerable": vals["vulnerable"],
            }
            for cat, vals in breakdown.items()
        ]
    )
    fig = px.bar(
        df,
        x="Category",
        y="Success rate (%)",
        color="Success rate (%)",
        color_continuous_scale="Reds",
        text="Vulnerable",
        title="Attack success rate by category",
    )
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True, hide_index=True)
