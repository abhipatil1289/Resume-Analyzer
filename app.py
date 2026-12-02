
import streamlit as st

from resume_parser import extract_resume_text
from crew import analyze_resume
from db import save_analysis


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

.main-title {
    font-size: 35px;
    font-weight: bold;
    color: #2563eb;
    text-align: center;
}

.sub-title {
    text-align: center;
    color: gray;
    font-size: 17px;
}

.stButton button {
    width: 100%;
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-size: 17px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# HEADER
# ---------------------------------

st.markdown(
    '<div class="main-title">AI-Powered Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Analyze your resume using 5 intelligent CrewAI agents'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------------------------
# PROJECT INFORMATION
# ---------------------------------

st.subheader("About Resume Analyzer")

st.write(
    """
    This application analyzes a candidate's resume against
    a job description using five specialized AI agents.

    It identifies skills, evaluates job matching,
    checks ATS compatibility and provides recommendations.
    """
)


# ---------------------------------
# FIVE AI AGENTS
# ---------------------------------

st.subheader("Our AI Agents")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("📄 Agent 1\n\nResume Parser")

with col2:
    st.info("🎯 Agent 2\n\nJob Matching Agent")

with col3:
    st.info("🔍 Agent 3\n\nSkill Gap Analyzer")

col4, col5 = st.columns(2)

with col4:
    st.info("⚙️ Agent 4\n\nATS Optimization Agent")

with col5:
    st.info("💡 Agent 5\n\nResume Recommendation Agent")


st.divider()


# ---------------------------------
# CANDIDATE INFORMATION
# ---------------------------------

st.subheader("Candidate Information")

col1, col2 = st.columns(2)

with col1:

    candidate_name = st.text_input(
        "Candidate Name",
        placeholder="Enter candidate name"
    )

with col2:

    job_role = st.text_input(
        "Job Role",
        placeholder="Example: Data Analyst"
    )


# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

st.subheader("Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume (PDF format)",
    type=["pdf"]
)


# ---------------------------------
# JOB DESCRIPTION
# ---------------------------------

st.subheader("Job Description")

job_description = st.text_area(
    "Paste the job description here",
    placeholder="Enter the complete job description...",
    height=200
)


# ---------------------------------
# ANALYZE RESUME
# ---------------------------------

if st.button("🚀 Analyze My Resume"):

    if not candidate_name.strip():

        st.warning("Please enter candidate name.")

    elif not job_role.strip():

        st.warning("Please enter the job role.")

    elif uploaded_file is None:

        st.warning("Please upload your resume.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            # Step 1: Extract resume text

            with st.spinner("Extracting resume information..."):

                uploaded_file.seek(0)

                resume_text = extract_resume_text(uploaded_file)

            # Step 2: Run five CrewAI agents

            with st.spinner(
                "Five AI agents are analyzing your resume..."
            ):

                result = analyze_resume(
                    resume_text,
                    job_description
                )

            # Step 3: Save analysis in MySQL

            with st.spinner("Saving analysis to MySQL..."):

                record_id = save_analysis(

                    candidate_name=candidate_name,

                    resume_filename=uploaded_file.name,

                    job_role=job_role,

                    job_description=job_description,

                    resume_text=resume_text,

                    analysis_report=result

                )

            # Step 4: Store results in session state

            st.session_state["analysis_result"] = result

            st.session_state["record_id"] = record_id

            st.session_state["candidate_name"] = candidate_name

            # Step 5: Success message

            st.success(
                "Resume analyzed and saved successfully!"
            )

            st.info(
                f"MySQL Record ID: {record_id}"
            )

        except Exception as e:

            st.error("Something went wrong!")

            st.exception(e)


# ---------------------------------
# DISPLAY FINAL REPORT
# ---------------------------------

if "analysis_result" in st.session_state:

    st.divider()

    st.header("📊 Resume Analysis Report")

    st.markdown(
        st.session_state["analysis_result"]
    )

    # ---------------------------------
    # DOWNLOAD REPORT
    # ---------------------------------

    st.download_button(

        label="📥 Download Analysis Report",

        data=st.session_state["analysis_result"],

        file_name="Resume_Analysis_Report.txt",

        mime="text/plain"
    )


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "AI Resume Analyzer | Powered by Python, "
    "CrewAI, Groq LLM, Streamlit and MySQL"
)
