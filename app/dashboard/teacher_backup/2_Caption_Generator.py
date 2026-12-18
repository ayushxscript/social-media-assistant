import streamlit as st
from api_client import PLATFORMS, TONES, call_api, pick

st.title("✍️ Caption & Hashtag Generator")
profile = st.session_state.get("profile", {})

with st.form("caption_form"):
    col1, col2 = st.columns(2)
    business_name = col1.text_input("Business name", value=profile.get("name", ""))
    platform = col2.selectbox("Platform", PLATFORMS, index=pick(PLATFORMS, profile.get("platform")))
    business_details = st.text_area("Business details", value=profile.get("description", ""))
    topic = st.text_input("Post topic", placeholder="Example: new hazelnut cold coffee")
    audience = st.text_input("Target audience", value=profile.get("audience", ""))
    col1, col2 = st.columns(2)
    tone = col1.selectbox("Tone", TONES, index=pick(TONES, profile.get("tone")))
    variations = col2.number_input("Number of variations", min_value=1, max_value=5, value=3)
    goal = st.text_input("Goal", placeholder="Example: encourage visits")
    keywords = st.text_input("Keywords to include (optional)")
    generate = st.form_submit_button("Generate captions")

if generate:
    with st.spinner("Writing captions..."):
        data, error = call_api("POST", "/api/captions/generate", json={
            "business_name": business_name, "business_details": business_details,
            "platform": platform, "topic": topic, "audience": audience,
            "tone": tone, "goal": goal, "keywords": keywords or None,
            "variations": int(variations),
        })
    if error:
        st.error(error)
    else:
        st.session_state["drafts"] = data["drafts"]
        st.success("Drafts generated. Edit one and click Save.")

for number, draft in enumerate(st.session_state.get("drafts", []), start=1):
    with st.container(border=True):
        st.subheader(f"Option {number}")
        caption = st.text_area("Caption", value=draft["caption"], key=f"caption_{draft['id']}")
        hashtags = st.text_input("Hashtags (separate with spaces)",
                                 value=" ".join(draft["hashtags"]), key=f"tags_{draft['id']}")
        cta = st.text_input("Call to action", value=draft["cta"], key=f"cta_{draft['id']}")
        if st.button("Save this draft", key=f"save_{draft['id']}"):
            data, error = call_api("PUT", f"/api/captions/{draft['id']}", json={
                "caption": caption, "hashtags": hashtags.split(), "cta": cta, "status": "approved",
            })
            if error:
                st.error(error)
            else:
                st.success("Saved as approved.")

if st.session_state.get("drafts"):
    st.caption("Captions are AI drafts. Check every fact before you post.")
