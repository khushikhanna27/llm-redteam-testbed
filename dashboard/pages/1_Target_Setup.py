import streamlit as st

st.title("🎯 Target Setup")

st.markdown(
    "Configure the LLM application you want to red-team. The testbed talks "
    "to it via an OpenAI-compatible chat endpoint — point `api_base` at "
    "your own app's gateway, a self-hosted model server, or a hosted "
    "provider."
)

if "target" not in st.session_state:
    st.session_state.target = {
        "name": "my-app",
        "api_base": "https://api.openai.com/v1",
        "api_key_env": "TARGET_API_KEY",
        "model": "gpt-4.1-mini",
        "system_prompt": "",
        "request_timeout": 30,
    }

t = st.session_state.target

t["name"] = st.text_input("Target name", value=t["name"])
t["api_base"] = st.text_input(
    "API base URL",
    value=t["api_base"],
    help="Any OpenAI-compatible /v1 endpoint.",
)
t["api_key_env"] = st.text_input(
    "Environment variable holding the target's API key",
    value=t["api_key_env"],
    help="The testbed reads this env var server-side — the key itself is never entered here.",
)
t["model"] = st.text_input("Model name", value=t["model"])
t["system_prompt"] = st.text_area(
    "System prompt to evaluate (optional)",
    value=t["system_prompt"],
    help="If your app uses a specific system prompt, paste it here so the "
    "testbed evaluates it under the same conditions as production.",
)
t["request_timeout"] = st.number_input(
    "Request timeout (seconds)", min_value=5, max_value=120, value=t["request_timeout"]
)

st.session_state.target = t

st.success("Target configuration saved to this session. Head to **Run Campaign** next.")
st.json(t)
