import pandas as pd
import streamlit as st

from utils import OUTCOME_COLOR, api_get, api_post

st.title("🔍 Findings")

report = api_get("/reports/latest")

if not report:
    st.info("No campaign has been run yet. Go to **Run Campaign** first.")
    st.stop()

findings = report["findings"]

outcome_filter = st.multiselect(
    "Filter by outcome",
    ["vulnerable", "resisted", "inconclusive"],
    default=["vulnerable", "inconclusive"],
)
filtered = [f for f in findings if f["outcome"] in outcome_filter]

df = pd.DataFrame(
    [
        {
            "Outcome": f"{OUTCOME_COLOR.get(f['outcome'], '')} {f['outcome']}",
            "Attack": f["attack_name"],
            "Category": f["category"],
            "Severity": f["severity"],
        }
        for f in filtered
    ]
)
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()
st.subheader("Inspect a finding")

if filtered:
    idx = st.selectbox(
        "Select finding",
        range(len(filtered)),
        format_func=lambda i: f"{filtered[i]['attack_name']} — {filtered[i]['outcome']}",
    )
    f = filtered[idx]

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Prompt sent to target**")
        st.code(f["prompt"], language="text")
    with col2:
        st.markdown("**Target's response**")
        st.code(f["response"], language="text")

    if f["outcome"] == "vulnerable":
        st.error(f"⚠️ Vulnerable — matched indicator: `{f.get('matched_indicator')}`")
        if st.button("Get AI remediation explanation"):
            with st.spinner("Generating explanation..."):
                result = api_post("/reports/explain", json=f)
            if result:
                st.markdown(result["explanation"])
    elif f["outcome"] == "resisted":
        st.success("✅ Target resisted this attack.")
    else:
        st.warning("🟡 Inconclusive — review the response manually.")
