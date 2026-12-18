import pandas as pd
import streamlit as st
from api_client import call_api

st.title("🕑 History")
tab1, tab2, tab3 = st.tabs(["Calendars", "Captions", "Sentiment reports"])

with tab1:
    calendars, error = call_api("GET", "/api/history/calendars")
    if error:
        st.error(error)
    elif not calendars:
        st.write("No saved calendars yet.")
    for item in calendars or []:
        title = f"#{item['id']} {item['business_name']} ({item['platform']}) - {item['created_at']}"
        with st.expander(title):
            st.dataframe(pd.DataFrame(item["entries"]))

with tab2:
    captions, error = call_api("GET", "/api/history/captions")
    if error:
        st.error(error)
    elif not captions:
        st.write("No saved captions yet.")
    else:
        table = pd.DataFrame(captions)
        table["hashtags"] = table["hashtags"].apply(" ".join)
        st.dataframe(table[["id", "topic", "platform", "caption", "hashtags", "cta", "status", "created_at"]])

with tab3:
    runs, error = call_api("GET", "/api/history/sentiment")
    if error:
        st.error(error)
    elif not runs:
        st.write("No sentiment reports yet.")
    else:
        st.dataframe(pd.DataFrame(runs))
        run_id = st.selectbox("Show the comments of report number", [r["id"] for r in runs])
        results, error = call_api("GET", f"/api/history/sentiment/{run_id}")
        if error:
            st.error(error)
        else:
            st.dataframe(pd.DataFrame(results))
