import streamlit as st
import asyncio
import sys
from modules.scraper import scrape_and_screenshot
from modules.ai_writer import spin_chapter
from modules.version_store import save_version, search_versions

# Fix for Windows event loop issue
if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

# Title of the app
st.title("📘 Automated Book Publication Workflow")

# URL input
url = st.text_input("Enter a Wikisource Chapter URL:")

# Main button to fetch and rewrite
if st.button("Fetch & Rewrite Chapter"):
    title, content, screenshot_path = scrape_and_screenshot(url)
    st.success(f"Fetched: {title}")
    
    st.image(screenshot_path, caption="Screenshot", use_container_width=True)  # ✅ Fixed deprecated parameter
    st.subheader("Original Content")
    st.text_area("Chapter Text", content[:3000], height=300)

    # Button to AI Rewrite the content
    if st.button("AI Rewrite Chapter"):
        spun = spin_chapter(content[:3000])
        st.subheader("AI Rewritten Chapter")
        st.text_area("Rewritten Text", spun, height=300)
        save_version(title, 1, spun, reward=0.9)  # Fixed reward for now
        st.success("Version 1 saved to ChromaDB")

# Search interface
query = st.text_input("🔍 Search Past Versions")
if st.button("Search Versions"):
    results = search_versions(query)
    for r in results['documents'][0]:
        st.markdown(f"**Match:**\n{r}")
