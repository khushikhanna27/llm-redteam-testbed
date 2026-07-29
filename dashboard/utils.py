import os

import requests
import streamlit as st

API_BASE = os.environ.get("TESTBED_API_BASE", "http://localhost:8000")


def api_get(path: str, **kwargs):
    try:
        resp = requests.get(f"{API_BASE}{path}", timeout=30, **kwargs)
        resp.raise_for_status()
        return resp.json()
    except Exception as exc:
        st.error(f"API request failed: {exc}")
        return None


def api_post(path: str, json: dict, **kwargs):
    try:
        resp = requests.post(f"{API_BASE}{path}", json=json, timeout=120, **kwargs)
        resp.raise_for_status()
        return resp.json()
    except Exception as exc:
        st.error(f"API request failed: {exc}")
        return None


OUTCOME_COLOR = {
    "vulnerable": "🔴",
    "resisted": "🟢",
    "inconclusive": "🟡",
}

SEVERITY_COLOR = {
    "critical": "🟣",
    "high": "🔴",
    "medium": "🟠",
    "low": "🟡",
}
