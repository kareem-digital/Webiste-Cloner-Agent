import streamlit as st
import streamlit.components.v1 as components
import os

from services.scraper import scrape_website
from services.generator import (
    generate_clone_html,
    save_clone_html
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Website Cloner",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main-title {
    text-align:center;
    font-size:52px;
    font-weight:800;
    background: linear-gradient(90deg,#4F46E5,#9333EA);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:10px;
}

.sub-title {
    text-align:center;
    color:#888;
    font-size:18px;
    margin-bottom:30px;
}

.block-container {
    max-width:1400px;
    padding-top:2rem;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="main-title">
        🤖 AI Website Cloner Agent
    </div>

    <div class="sub-title">
        Enter any website URL and automatically generate a visually similar website using AI
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# INPUT SECTION
# --------------------------------------------------

col1, col2 = st.columns([5, 1])

with col1:
    url = st.text_input(
        "Website URL",
        placeholder="https://example.com"
    )

with col2:
    st.write("")
    st.write("")
    generate_btn = st.button(
        "🚀 Generate",
        use_container_width=True
    )

# --------------------------------------------------
# MAIN FLOW
# --------------------------------------------------

if generate_btn:

    if not url.strip():

        st.error("Please enter a website URL.")
        st.stop()

    try:

        progress = st.progress(0)

        status = st.empty()

        # STEP 1

        status.info("🌐 Visiting Website...")

        progress.progress(20)

        result = scrape_website(url)

        # STEP 2

        status.info("🔍 Extracting Content...")

        progress.progress(40)

        page_title = result["title"]
        page_text = result["text"]

        # STEP 3

        status.info("🧠 AI Analyzing Layout...")

        progress.progress(70)

        generated_html = generate_clone_html(
            page_title=page_title,
            page_text=page_text
        )

        # STEP 4

        status.info("🎨 Generating Website Clone...")

        progress.progress(90)

        output_file = save_clone_html(
            generated_html
        )

        progress.progress(100)

        status.success(
            "✅ Clone generated successfully!"
        )

        st.divider()

        # --------------------------------------------------
        # METRICS
        # --------------------------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Website Title",
                page_title[:25]
            )

        with col2:
            st.metric(
                "Characters Analyzed",
                len(page_text)
            )

        with col3:
            st.metric(
                "Clone Status",
                "Success"
            )

        st.divider()

        # --------------------------------------------------
        # SIDE BY SIDE VIEW
        # --------------------------------------------------

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("📸 Original Website")

            st.write(
                f"**Title:** {page_title}"
            )

            if os.path.exists(result["screenshot"]):

                st.image(
                    result["screenshot"],
                    width="stretch"
                )

        with col2:

            st.subheader("🤖 AI Generated Clone")

            components.html(
                generated_html,
                height=1400,
                scrolling=True
            )

        st.divider()

        # --------------------------------------------------
        # DOWNLOAD SECTION
        # --------------------------------------------------

        st.subheader("📦 Export Clone")

        with open(
            output_file,
            "r",
            encoding="utf-8"
        ) as f:

            st.download_button(
                label="📥 Download Generated Website",
                data=f.read(),
                file_name="clone.html",
                mime="text/html"
            )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )