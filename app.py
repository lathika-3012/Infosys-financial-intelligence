import streamlit as st
from rag import ask_question

st.set_page_config(
    page_title="Infosys Financial Intelligence",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Professional styling
# -----------------------------

st.markdown(
    """
    <style>
    .stApp {
        background-color: #f5f7fa;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 35px;
    }

    .main-header {
        background-color: #102a43;
        padding: 28px 32px;
        border-radius: 12px;
        margin-bottom: 25px;
    }

    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 32px;
    }

    .main-header p {
        color: #d9e2ec;
        margin-top: 8px;
        font-size: 15px;
    }

    .result-box {
        background-color: white;
        border-left: 5px solid #1976d2;
        padding: 22px;
        border-radius: 10px;
        margin-top: 15px;
        border-top: 1px solid #d9e2ec;
        border-right: 1px solid #d9e2ec;
        border-bottom: 1px solid #d9e2ec;
    }

    .result-title {
        color: #1976d2;
        font-size: 13px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .source-box {
        background-color: white;
        padding: 12px 15px;
        border: 1px solid #d9e2ec;
        border-radius: 8px;
        margin-bottom: 8px;
    }

    .footer {
        text-align: center;
        color: #829ab1;
        font-size: 12px;
        margin-top: 45px;
        padding-top: 20px;
        border-top: 1px solid #d9e2ec;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Header
# -----------------------------

st.markdown(
    """
    <div class="main-header">
        <h1>📊 Infosys Financial Intelligence</h1>
        <p>
            Financial report analysis using
            Retrieval-Augmented Generation
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Report overview
# -----------------------------

st.subheader("Report Overview")

st.write(
    "Analyze information from Infosys quarterly and annual "
    "financial reports using natural-language questions."
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Reports", "4")

with col2:
    st.metric("Coverage", "FY2026")

with col3:
    st.metric("Company", "Infosys")

with col4:
    st.metric("Indexed Chunks", "111")

st.divider()

# -----------------------------
# Question section
# -----------------------------

st.subheader("Financial Research")

st.write(
    "Ask about revenue, profitability, earnings, financial "
    "ratios, or quarterly performance."
)

question = st.text_input(
    "Your question",
    placeholder="Example: What was the gross profit / revenue percentage for 2026?"
)

if st.button("Analyze Report", type="primary"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:

        with st.spinner("Analyzing the financial reports..."):

            try:

                answer, documents = ask_question(question)

                st.subheader("Analysis")

                st.markdown(
                    f"""
                    <div class="result-box">
                        <div class="result-title">
                            REPORT-GROUNDED RESULT
                        </div>
                        <div style="font-size:18px; color:#243b53;">
                            {answer}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.subheader("Sources")

                sources = []

                for document in documents:

                    source = document.metadata.get(
                        "source",
                        "Unknown"
                    )

                    if source not in sources:
                        sources.append(source)

                for source in sources:

                    st.markdown(
                        f"""
                        <div class="source-box">
                            📄 {source}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                st.info(
                    "The response is generated using the indexed "
                    "Infosys financial reports."
                )

            except Exception as e:

                st.error(
                    f"Unable to process the question: {e}"
                )

# -----------------------------
# Suggested questions
# -----------------------------

st.subheader("Suggested Questions")

st.write(
    "• What was the operating profit percentage in 2026?"
)

st.write(
    "• What was Infosys basic EPS in 2026?"
)

st.write(
    "• What was the gross profit / revenue percentage in Q3 2026?"
)

# -----------------------------
# About
# -----------------------------

with st.expander("About this project"):

    st.write(
        "Infosys Financial Intelligence is a document-grounded "
        "financial question-answering application. It uses "
        "Retrieval-Augmented Generation to retrieve relevant "
        "sections from financial reports before generating "
        "a response."
    )

    st.write(
        "Technology used: Python, LangChain, OpenAI, "
        "ChromaDB and Streamlit."
    )

# -----------------------------
# Footer
# -----------------------------

st.markdown(
    """
    <div class="footer">
        <b>Infosys Financial Intelligence</b><br><br>
        AI-powered financial report analysis using
        Retrieval-Augmented Generation
        <br><br>
        Developed as part of the
        <b>HCLTech × The Economic Times</b>
        AI Skills for the Future program.
    </div>
    """,
    unsafe_allow_html=True
)