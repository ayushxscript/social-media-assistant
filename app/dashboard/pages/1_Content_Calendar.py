from datetime import date, timedelta

import pandas as pd
import streamlit as st

from api_client import ApiError, call_api

st.set_page_config(page_title="Content Calendar", page_icon="📅", layout="wide")
st.title("📅 Content Calendar Generator")

with st.form("calendar_form"):
    col1, col2 = st.columns(2)
    with col1:
        business_name = st.text_input("Business name", placeholder="Fresh Bites Cafe")
        business_type = st.text_input("Business type", placeholder="Cafe")
        target_audience = st.text_input("Target audience", placeholder="College students")
        platform = st.selectbox("Platform", ["Instagram", "Facebook", "LinkedIn", "X (Twitter)", "YouTube"])
    with col2:
        goal = st.selectbox(
            "Goal", ["Increase footfall", "Brand awareness", "Increase sales", "Grow followers", "Launch a product"]
        )
        start_date = st.date_input("Start date", value=date.today())
        end_date = st.date_input("End date", value=date.today() + timedelta(days=6))
        posts_per_week = st.slider("Posts per week", 1, 14, 3)
    submitted = st.form_submit_button("Generate calendar")

if submitted:
    payload = {
        "business_name": business_name,
        "business_type": business_type,
        "target_audience": target_audience,
        "platform": platform,
        "goal": goal,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "posts_per_week": posts_per_week,
    }
    try:
        with st.spinner("Gemini is making your calendar..."):
            result = call_api("POST", "/calendar/generate", payload)
        table = pd.DataFrame(result["posts"])
        st.success(f"Done! {len(table)} posts planned.")
        st.dataframe(table, use_container_width=True)
        st.download_button(
            "Download as CSV", table.to_csv(index=False), "content_calendar.csv", "text/csv"
        )
    except ApiError as error:
        st.error(str(error))