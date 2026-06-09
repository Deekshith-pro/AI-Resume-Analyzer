import streamlit as st
from PyPDF2 import PdfReader
from analyzer import (
    extract_skills,
    calculate_score
)

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄"
)

st.title("📄 AI Resume Analyzer")

resume_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if st.button("Analyze Resume"):

    if resume_file and job_description:

        pdf = PdfReader(resume_file)

        resume_text = ""

        for page in pdf.pages:
            resume_text += page.extract_text()

        resume_skills = extract_skills(
            resume_text
        )

        jd_skills = extract_skills(
            job_description
        )

        score, missing_skills = calculate_score(
            resume_skills,
            jd_skills
        )

        st.success(
            f"ATS Score: {score}%"
        )

        st.subheader(
            "Skills Found"
        )

        st.write(resume_skills)

        st.subheader(
            "Missing Skills"
        )

        st.write(missing_skills)

        if score >= 80:

            st.success(
                "Excellent Match"
            )

        elif score >= 60:

            st.warning(
                "Good Match"
            )

        else:

            st.error(
                "Needs Improvement"
            )