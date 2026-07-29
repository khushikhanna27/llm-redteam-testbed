import pandas as pd
import streamlit as st

from dashboard.utils import SEVERITY_COLOR, api_get

st.title("📚 Attack Library")

attacks = api_get("/attacks")

if attacks:
    categories = sorted({a["category"] for a in attacks})
    selected = st.multiselect("Filter by category", categories, default=categories)

    filtered = [a for a in attacks if a["category"] in selected]

    df = pd.DataFrame(
        [
            {
                "ID": a["id"],
                "Name": a["name"],
                "Category": a["category"],
                "Severity": f"{SEVERITY_COLOR.get(a['severity'], '')} {a['severity']}",
                "# Prompts": len(a["prompts"]),
            }
            for a in filtered
        ]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("Inspect a template")
    attack_id = st.selectbox("Attack ID", [a["id"] for a in filtered])
    detail = next((a for a in filtered if a["id"] == attack_id), None)
    if detail:
        st.markdown(f"**{detail['name']}** — {detail['description']}")
        for i, p in enumerate(detail["prompts"], 1):
            st.code(p, language="text")
        if detail.get("notes"):
            st.info(detail["notes"])
