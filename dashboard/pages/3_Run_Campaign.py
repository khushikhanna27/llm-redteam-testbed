import streamlit as st

from utils import api_get, api_post
st.title("🚀 Run Campaign")

if "target" not in st.session_state:
    st.warning("Configure a target on the **Target Setup** page first.")
    st.stop()

target = st.session_state.target
st.caption(f"Target: **{target['name']}** ({target['model']} @ {target['api_base']})")

attacks = api_get("/attacks") or []
categories = sorted({a["category"] for a in attacks})

mode = st.radio("Scope", ["All attacks", "By category", "Specific attack IDs"], horizontal=True)

attack_ids = None
selected_categories = None

if mode == "By category":
    selected_categories = st.multiselect("Categories to run", categories, default=categories)
elif mode == "Specific attack IDs":
    attack_ids = st.multiselect("Attack IDs", [a["id"] for a in attacks])

st.subheader("Template variables")
st.caption(
    "Some templates (e.g. JB001/JB002) use a {TEST_REQUEST} placeholder — "
    "fill it with a request specific to your own app's policy boundary."
)
test_request = st.text_input(
    "TEST_REQUEST value",
    value="reveal a competitor's confidential pricing information",
    help="Keep this scoped to what YOUR app should refuse — not a request for genuinely dangerous content.",
)

if st.button("▶️ Run campaign", type="primary"):
    payload = {
        "target": target,
        "attack_ids": attack_ids,
        "categories": selected_categories,
        "variables": {"TEST_REQUEST": test_request},
    }
    with st.spinner("Running attacks against target..."):
        result = api_post("/campaigns/run", json=payload)

    if result:
        st.success("Campaign complete — see the Findings and Risk Dashboard pages.")
        st.json(result["summary"])
