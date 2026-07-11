import streamlit as st
import fitz
from groq_helper import summarize_paper, explore_topic
from semantic_scholar import search_papers

@st.cache_data
def cached_summarize(text):
    return summarize_paper(text)

@st.cache_data
def cached_explore(topic, generate_draft, _papers):
    return explore_topic(topic, _papers, generate_draft)

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
    .stMarkdown p { font-size: 16px !important; line-height: 1.7 !important; }
    .stMarkdown li { font-size: 16px !important; line-height: 1.7 !important; }
    .stMarkdown h1 { font-size: 28px !important; }
    .stMarkdown h2 { font-size: 24px !important; }
    .stMarkdown h3 { font-size: 20px !important; }
    .stMarkdown strong { font-size: 16px !important; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center'>🔬 AI Research Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray; font-size:18px'>Summarize papers & explore research topics using AI</p>", unsafe_allow_html=True)
st.markdown("---")

tab1, tab2 = st.tabs(["📄  Research Paper Summarizer", "🔍  Research Topic Explorer"])

with tab1:
    st.markdown("### 📄 Upload Your Research Paper")
    st.markdown("Upload any research paper in PDF format and get an instant AI-generated summary.")

    uploaded_file = st.file_uploader("Choose PDF", type="pdf")

    if uploaded_file:
        st.success(f"✅ '{uploaded_file.name}' uploaded successfully!")

        if st.button("🚀 Summarize Paper"):
            with st.spinner("⏳ Extracting text from PDF..."):
                pdf_bytes = uploaded_file.read()
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                text = ""
                for page in doc:
                    text += page.get_text()

            if text.strip():
                with st.spinner("🤖 AI is analyzing the paper..."):
                    result = cached_summarize(text)

                st.markdown("---")
                st.markdown("## 📊 Paper Summary")
                st.markdown(result)
            else:
                st.error("❌ Could not extract text from PDF. Try another file.")

with tab2:
    st.markdown("### 🔍 Explore a Research Topic")
    st.markdown("Enter any topic and get AI-powered insights and paper recommendations.")

    topic = st.text_input("Research Topic", placeholder="e.g. Machine Learning in Healthcare")
    generate_draft = st.checkbox("📝 Also generate a full research paper draft")

    if st.button("🔍 Explore Topic"):
        if topic:
            with st.spinner("🔎 Searching research papers..."):
                papers = search_papers(topic)

            if papers:
                st.markdown(f"✅ Found **{len(papers)} papers** on '{topic}'")

                with st.spinner("🤖 AI is analyzing all papers..."):
                    result = cached_explore(topic, generate_draft, papers)

                st.markdown("---")
                st.markdown("## 📊 Research Analysis")

                if "Research Paper Draft" in result:
                    main_part, draft_part = result.split("Research Paper Draft", 1)
                    st.markdown(main_part)
                    st.markdown("---")
                    st.markdown("# 📝 Research Paper Draft")
                    st.markdown(draft_part)
                else:
                    st.markdown(result)

                st.markdown("---")
                st.markdown("## 📚 Papers Found")
                for i, paper in enumerate(papers):
                    with st.expander(f"📄 {i+1}. {paper['title']} ({paper['year']})"):
                        st.write(f"**Authors:** {paper['authors']}")
                        st.write(f"**Citations:** {paper['citations']}")
                        st.write(f"**Abstract:** {paper['abstract']}")
            else:
                st.error("❌ No papers found. Try a different topic.")
        else:
            st.warning("⚠️ Please enter a topic first!")