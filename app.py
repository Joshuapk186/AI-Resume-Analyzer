import streamlit as st

from resume_parser import extract_text
from ai_analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer")

st.title(" AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

job_description = st.text_area(
    "Paste the Job Description"
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if job_description == "":
        st.warning("Please enter a job description.")
        st.stop()

    with st.spinner("Reading Resume..."):
        resume_text = extract_text(uploaded_file)
        st.write("Characters extracted:", len(resume_text))
    with st.expander("View Extracted Resume Text"):
        assert isinstance(resume_text, object)
        st.text(resume_text)
    with st.spinner("Analyzing Resume..."):
        result = analyze_resume(resume_text, job_description)

    score = result["score"]

    st.subheader("ATS Resume Score")

    st.progress(score / 100)

    st.metric("Score", f"{score}/100")
    st.subheader("Matching Skills")

    for skill in result["matching_skills"]:
        st.success(skill)

    st.subheader("Missing Skills")

    for skill in result["missing_skills"]:
        st.error(skill)

    st.subheader("Strengths")

    for item in result["strengths"]:
        st.write("•", item)

    st.subheader("⚠ Weaknesses")

    for item in result["weaknesses"]:
        st.write("•", item)

    st.subheader("Suggestions")

    for item in result["suggestions"]:
        st.info(item)