import streamlit as st

st.set_page_config(page_title="AI Social Media Assistant", page_icon="📣", layout="wide")

st.title("📣 AI Social Media Marketing Assistant")
st.write("Plan posts, write captions and understand comments. It only gives suggestions. It never posts online.")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📅 Content Calendar")
    st.write("Get a day-by-day posting plan for your business.")

with col2:
    st.subheader("✍️ Caption Generator")
    st.write("Get caption options with hashtags in the tone you choose.")

with col3:
    st.subheader("💬 Sentiment Analysis")
    st.write("Check if comments are Positive, Negative or Neutral.")

st.divider()
st.info("Use the menu on the left to open a page. The API must be running in another terminal.")