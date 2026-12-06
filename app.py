import json
from pathlib import Path
import streamlit as st
from engine import plan

st.set_page_config(page_title="wanderlens", layout="wide")
st.title("wanderlens")
st.caption("v0.1 · local rule-based prototype")
st.info("Schedules supplied candidate activities by traveller profile, daily time and activity budget. Preserves source links and flags unscheduled items. Does not fetch social media, validate accessibility, optimise geographical routes or verify current prices and hours.")
raw = st.text_area("Edit the example input (JSON)", (Path(__file__).parent/"examples"/"sample.json").read_text(encoding="utf-8"), height=360)
if st.button("Evaluate"):
    try:
        data = json.loads(raw)
        result = plan(data['candidates'], data['days'], data['profile'], data['daily_minutes'], data['daily_budget'])
        st.session_state["result"] = result
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        st.session_state.pop("result", None)
        st.error(f"Invalid input: {exc}")
if "result" in st.session_state:
    st.json(st.session_state["result"])
    st.download_button("Download result", json.dumps(st.session_state["result"],indent=2),"result.json","application/json")
