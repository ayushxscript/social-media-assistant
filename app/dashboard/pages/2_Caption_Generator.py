import streamlit as st

from api_client import ApiError, call_api

st.set_page_config(page_title="Caption Generator", page_icon="✍️", layout="wide")
st.title("✍️ Caption and Hashtag Generator")

with st.form("caption_form"):
    business_name = st.text_input("Business name", placeholder="Fresh Bites Cafe")
    topic = st.text_input("Post topic", placeholder="New winter menu")
    col1, col2, col3 = st.columns(3)
    with col1:
        platform = st.selectbox("Platform", ["Instagram", "Facebook", "LinkedIn", "X (Twitter)", "YouTube"])
    with col2:
        tone = st.selectbox("Tone", ["Friendly", "Professional", "Funny", "Inspirational", "Urgent"])
    with col3:
        num_options = st.slider("Number of options", 1, 5, 3)
    submitted = st.form_submit_button("Generate captions")

if submitted:
    payload = {
        "business_name": business_name,
        "topic": topic,
        "platform": platform,
        "tone": tone,
        "num_options": num_options,
    }
    try:
        with st.spinner("Writing captions..."):
            result = call_api("POST", "/captions/generate", payload)
        for number, option in enumerate(result["captions"], start=1):
            with st.container(border=True):
                st.markdown(f"**Option {number}**")
                st.write(option["caption"])
                st.code(" ".join(option["hashtags"]), language=None)
    except ApiError as error:
        st.error(str(error))