import streamlit as st
from briefing import DEFAULT_FEEDS, fetch_headlines, make_digest

st.set_page_config(page_title="Morning Briefing", page_icon="☀️", layout="wide")
st.title("☀️ Morning Briefing")
st.caption("A compact reading list built from public RSS feeds.")
limit = st.slider("Maximum headlines per source", 1, 15, 5)
if st.button("Refresh briefing", type="primary"):
    with st.spinner("Fetching public RSS feeds..."):
        st.session_state["headlines"] = fetch_headlines(limit=limit)
items = st.session_state.get("headlines", [])
if items:
    sources = ["All"] + sorted({item["source"] for item in items})
    selected = st.selectbox("Filter by source", sources)
    visible = items if selected == "All" else [item for item in items if item["source"] == selected]
    for item in visible:
        st.subheader(item["title"])
        st.caption(f'{item["source"]} · {item["published"] or "Date not provided"}')
        if item["link"]:
            st.markdown(f'[Read original article]({item["link"]})')
    st.download_button("Download Markdown digest", make_digest(visible), "morning-briefing.md", "text/markdown")
else:
    st.info("Select Refresh briefing to fetch the latest available headlines.")
st.caption("Feeds: " + ", ".join(DEFAULT_FEEDS.keys()))
