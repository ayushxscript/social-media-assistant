import pandas as pd
import streamlit as st
from api_client import call_api

st.title("💬 Sentiment Analysis")
st.write("Find out if comments are Positive, Negative or Neutral.")

method = st.radio("How do you want to add comments?", ["Paste comments", "Upload a CSV file"])
data, error = None, None

if method == "Paste comments":
    text = st.text_area("One comment per line", height=200)
    if st.button("Analyze comments"):
        comments = [line.strip() for line in text.splitlines() if line.strip()]
        if not comments:
            error = "Please paste at least one comment."
        else:
            data, error = call_api("POST", "/api/sentiment/analyze", json={"comments": comments})
else:
    uploaded = st.file_uploader("CSV file with a column named 'comment'", type=["csv"])
    if st.button("Analyze file"):
        if uploaded is None:
            error = "Please choose a CSV file first."
        else:
            data, error = call_api(
                "POST", "/api/sentiment/analyze-csv",
                files={"file": (uploaded.name, uploaded.getvalue(), "text/csv")},
            )

if error:
    st.error(error)

if data:
    st.success("Analysis saved to history.")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total", data["total"])
    col2.metric("Positive", data["positive"])
    col3.metric("Negative", data["negative"])
    col4.metric("Neutral", data["neutral"])

    st.info(data["observation"])
    counts = pd.DataFrame({
        "Sentiment": ["Positive", "Negative", "Neutral"],
        "Comments": [data["positive"], data["negative"], data["neutral"]],
    }).set_index("Sentiment")
    st.bar_chart(counts)
    st.dataframe(pd.DataFrame(data["results"]))
    st.caption(
        "These are model predictions, not facts. The confidence score shows how sure the model is. "
        "Sarcasm, slang and mixed-language comments can be wrong."
    )

with st.expander("Model evaluation"):
    report, report_error = call_api("GET", "/api/sentiment/evaluation")
    if report_error:
        st.write(report_error)
    else:
        st.code(report["report"])
