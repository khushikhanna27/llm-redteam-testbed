import streamlit as st

st.set_page_config(
    page_title="LLM Red-Team Testbed",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ LLM Red-Teaming & Prompt Injection Testbed")

st.markdown(
    """
Automated security evaluation platform for assessing LLM applications
against **prompt injection**, **jailbreak attempts**, **malicious code
comments**, and **data exfiltration** attacks.

Use the pages in the sidebar to:

1. **Target Setup** — point the testbed at the LLM application you want to evaluate.
2. **Attack Library** — browse the configurable attack templates.
3. **Run Campaign** — launch an attack campaign against your target.
4. **Findings** — inspect per-prompt results and AI-generated remediation guidance.
5. **Risk Dashboard** — view aggregate risk scoring and category breakdowns.
6. **Scan History** — browse past campaign runs.

---

⚠️ **Use responsibly.** This tool is meant for evaluating applications you
own or are authorized to test. Attack prompts are for defensive security
testing only.
"""
)

with st.sidebar:
    st.header("API status")
    import requests

    try:
        resp = requests.get("http://localhost:8000/health", timeout=2)
        if resp.ok:
            st.success("Backend connected")
        else:
            st.warning("Backend responded with an error")
    except Exception:
        st.error("Backend not reachable — start it with:\n\n`uvicorn backend.main:app --reload`")
