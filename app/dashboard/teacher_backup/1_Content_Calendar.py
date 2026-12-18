import datetime

import pandas as pd
import streamlit as st
from api_client import PLATFORMS, TONES, call_api, pick

st.title("🗓️ Content Calendar")
profile = st.session_state.get("profile", {})

with st.form("calendar_form"):
    col1, col2 = st.columns(2)
    business_name = col1.text_input("Business name", value=profile.get("name", ""))
    platform = col2.selectbox("Platform", PLATFORMS, index=pick(PLATFORMS, profile.get("platform")))
    description = st.text_area("Business description / niche", value=profile.get("description", ""))
    audience = st.text_input("Target audience", value=profile.get("audience", ""))
    goal = st.text_input("Marketing goal", placeholder="Example: increase awareness")
    col1, col2, col3 = st.columns(3)
    start_date = col1.date_input("Start date", datetime.date.today())
    days = col2.number_input("Number of days", min_value=1, max_value=31, value=14)
    posts_per_week = col3.number_input("Posts per week", min_value=1, max_value=7, value=5)
    tone = st.selectbox("Brand tone", TONES, index=pick(TONES, profile.get("tone")))
    focus = st.text_input("Optional focus", placeholder="Example: new menu item")
    generate = st.form_submit_button("Generate calendar")

if generate:
    with st.spinner("Asking Gemini for a plan..."):
        data, error = call_api("POST", "/api/calendar/generate", json={
            "business_name": business_name, "description": description,
            "audience": audience, "platform": platform, "goal": goal,
            "start_date": start_date.isoformat(), "days": int(days),
            "posts_per_week": int(posts_per_week), "tone": tone,
            "focus": focus or None,
        })
    if error:
        st.error(error)
    else:
        st.session_state["calendar"] = data
        st.success("Calendar generated and saved.")

if "calendar" in st.session_state:
    calendar = st.session_state["calendar"]
    st.subheader("Review and edit")
    st.caption("These are AI suggestions, not verified trends. Edit anything you like, then save.")

    table = pd.DataFrame(calendar["entries"])
    edited = st.data_editor(table, num_rows="dynamic", key="calendar_editor")

    if st.button("Save changes"):
        entries = edited.dropna(how="all").fillna("").to_dict("records")
        data, error = call_api("PUT", f"/api/calendar/{calendar['id']}", json={"entries": entries})
        if error:
            st.error(error)
        else:
            st.success("Your changes are saved.")
