import streamlit as st
from api_client import PLATFORMS, TONES, call_api, pick

st.set_page_config(page_title="Social Media Assistant", page_icon="📣", layout="wide")

st.title("📣 AI Social Media Marketing Assistant")
st.write(
    "Plan posts, write captions and understand audience comments. "
    "Everything here is a **suggestion**. Please review and edit it before you use it. "
    "This app never posts anything for you."
)

# load the last saved profile once
if "profile" not in st.session_state:
    saved_profile, _ = call_api("GET", "/api/profile")
    if saved_profile:
        st.session_state["profile"] = saved_profile
profile = st.session_state.get("profile", {})

st.header("Business profile")
st.caption("Saved here, then used to fill the other pages.")

with st.form("profile_form"):
    name = st.text_input("Business name", value=profile.get("name", ""))
    description = st.text_area("Business description / niche", value=profile.get("description", ""))
    audience = st.text_input("Target audience", value=profile.get("audience", ""))
    col1, col2 = st.columns(2)
    platform = col1.selectbox("Main platform", PLATFORMS, index=pick(PLATFORMS, profile.get("platform")))
    tone = col2.selectbox("Brand tone", TONES, index=pick(TONES, profile.get("tone")))
    save = st.form_submit_button("Save profile")

if save:
    data, error = call_api("POST", "/api/profile", json={
        "name": name, "description": description, "audience": audience,
        "tone": tone, "platform": platform,
    })
    if error:
        st.error(error)
    else:
        st.session_state["profile"] = data
        st.success("Profile saved. The other pages will use it.")

st.header("Recent activity")
col1, col2, col3 = st.columns(3)
for column, title, path in [
    (col1, "Saved calendars", "/api/history/calendars"),
    (col2, "Caption drafts", "/api/history/captions"),
    (col3, "Sentiment reports", "/api/history/sentiment"),
]:
    items, error = call_api("GET", path)
    if error:
        column.warning(error)
    else:
        column.metric(title, len(items))

st.info("Use the pages in the left menu: Content Calendar, Caption Generator, Sentiment Analysis and History.")
