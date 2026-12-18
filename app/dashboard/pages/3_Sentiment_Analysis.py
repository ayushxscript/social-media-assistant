import pandas as pd
import streamlit as st

from api_client import ApiError, call_api

st.set_page_config(page_title="Sentiment Analysis", page_icon="💬", layout="wide")
st.title("💬 Sentiment Analysis")

paste_tab, csv_tab = st.tabs(["Paste comments", "Upload CSV"])
comments = []

with paste_tab:
    text = st.text_area("One comment per line", height=200)
    if st.button("Analyze pasted comments"):
        comments = [line.strip() for line in text.splitlines() if line.strip()]
        if not comments:
            st.warning("Please type at least one comment.")

with csv_tab:
    uploaded = st.file_uploader("Choose a CSV file", type=["csv"])
    if uploaded is not None:
        data = pd.read_csv(uploaded)
        column = st.selectbox("Which column has the comments?", data.columns)
        if st.button("Analyze CSV"):
            comments = data[column].dropna().astype(str).tolist()

if comments:
    try:
        with st.spinner("Analyzing..."):
            result = call_api("POST", "/sentiment/predict", {"comments": comments})
        table = pd.DataFrame(result["results"])
        st.success(f"Analyzed {len(table)} comments.")
        st.info(result["observation"])
        st.bar_chart(pd.Series(result["counts"]))
        st.dataframe(table, use_container_width=True)
        st.download_button(
            "Download results", table.to_csv(index=False), "sentiment_results.csv", "text/csv"
        )
    except ApiError as error:
        st.error(str(error))