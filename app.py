import streamlit as st

from services.fact_check import check_fact
from services.news_api import get_news
from services.ai_reasoning import analyze_with_ai
from utils.helper import format_output


# --------------------------
# Page Config
# --------------------------
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="centered"
)


# --------------------------
# Your ORIGINAL UI (UNCHANGED)
# --------------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
}

.main-card{
    background:white;
    padding:35px;
    border-radius:15px;
    box-shadow:0 10px 25px rgba(0,0,0,0.2);
    margin-bottom:25px;
}

.title{
    text-align:center;
    font-size:40px;
    font-weight:800;
    color:#1f2937;
}

.subtitle{
    text-align:center;
    font-size:18px;
    color:#555;
    margin-top:10px;
}

.stTextArea textarea{
    border:2px solid #e5e7eb !important;
    padding:15px !important;
}

.stButton>button{
    background: linear-gradient(90deg,#667eea,#764ba2);
    color:white;
    border:none;
    padding:12px;
    border-radius:8px;
    font-size:18px;
    font-weight:600;
}

.real{
    background:#e8f8f1;
    padding:15px;
    border-radius:10px;
    text-align:center;
    color:#0f9d58;
    font-size:22px;
    font-weight:bold;
}

.fake{
    background:#fdecea;
    padding:15px;
    border-radius:10px;
    text-align:center;
    color:#d93025;
    font-size:22px;
    font-weight:bold;
}

.word{
    background:#ffffff;
    color:#000000;
    padding:8px 14px;
    border-radius:25px;
    margin:5px;
    display:inline-block;
    border:1px solid #d1d5db;
}

.footer{
    text-align:center;
    color:#ddd;
    font-size:12px;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------
# Header
# --------------------------
st.markdown("""
<div class="main-card">
<div class="title">📰 Fake News Detector</div>
<div class="subtitle">
Paste any news headline to check whether it is <b>Fake</b> or <b>Real</b>.
</div>
</div>
""", unsafe_allow_html=True)


# --------------------------
# Input Section
# --------------------------
st.markdown('<div class="main-card">', unsafe_allow_html=True)

headline = st.text_area(
    "Enter News Headline",
    height=150,
    placeholder="Paste headline here..."
)


# --------------------------
# Analyze Button (UPDATED LOGIC)
# --------------------------
if st.button("Analyze News", use_container_width=True):

    if headline.strip() == "":
        st.warning("⚠️ Please enter a headline.")

    else:

        with st.spinner("Analyzing using real-time APIs..."):

            # 1️⃣ Fact Check
            fact_data = check_fact(headline)

            # 2️⃣ News API
            news_data = get_news(headline)

            # 3️⃣ AI Reasoning
            ai_result = analyze_with_ai(headline, fact_data, news_data)

            prediction, explanation = format_output(ai_result)

        # --------------------------
        # RESULT DISPLAY
        # --------------------------
        if prediction.upper() == "REAL":
            st.markdown('<div class="real">✅ REAL NEWS</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="fake">⚠️ FAKE NEWS</div>', unsafe_allow_html=True)

        st.write(f"**Explanation:** {explanation}")

        # --------------------------
        # FACT CHECK DISPLAY
        # --------------------------
        if fact_data:
            st.subheader("Fact Check Results")

            for item in fact_data:
                st.write(f"**Claim:** {item['claim']}")
                st.write(f"**Source:** {item['source']}")
                st.write(f"**Rating:** {item['rating']}")
                st.write("---")

        # --------------------------
        # NEWS DISPLAY
        # --------------------------
        if news_data:
            st.subheader("Related News")

            for article in news_data:
                st.write(f"**{article['title']}**")
                st.write(f"Source: {article['source']}")
                st.write(article["url"])
                st.write("---")


st.markdown("</div>", unsafe_allow_html=True)


# --------------------------
# Footer
# --------------------------
st.markdown("""
<div class="footer">
© 2026 Fake News Detector • Powered by AI & Real-Time APIs
</div>
""", unsafe_allow_html=True)