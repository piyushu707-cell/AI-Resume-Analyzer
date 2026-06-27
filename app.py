import streamlit as st

from ingestion.ingest import ResumeIngestionPipeline

from pipeline.runnable_pipeline import ResumeRunnablePipeline

from report.report_generator import ReportGenerator

from utils.helpers import save_uploaded_file

from utils.parser import parse_resume

from config.config import (
    UPLOAD_FOLDER
)

st.set_page_config(

    page_title="AI Resume Analyzer",

    layout="wide"

)

st.title("AI Resume Analyzer")

st.write(
    "LangChain + Runnable + RAG + Groq"
)

# Sidebar

st.sidebar.header("Database")

if st.sidebar.button("Create Resume Database"):

    ResumeIngestionPipeline().run()

    st.sidebar.success(
        "Resume Database Created!"
    )

uploaded_resume = st.file_uploader(

    "Upload Resume",

    type=["pdf", "docx", "txt"]

)

job_description = st.text_area(

    "Paste Job Description"

)

if uploaded_resume:

    file_path = save_uploaded_file(

        uploaded_resume,

        UPLOAD_FOLDER

    )

    resume_text = parse_resume(

        file_path

    )

    st.success("Resume Uploaded")

    if st.button("Analyze Resume"):

        with st.spinner(

                "Analyzing..."

        ):

            pipeline = ResumeRunnablePipeline()

            llm_output = pipeline.invoke(

                resume_text,

                job_description

            )

            report = ReportGenerator().generate(

                llm_output,

                resume_text,

                job_description

            )

        st.header("ATS Score")

        st.metric(

            "Score",

            f"{report['ATS Score']}%"

        )

        st.header("Analysis")

        st.markdown(

            report["LLM Analysis"]

        )