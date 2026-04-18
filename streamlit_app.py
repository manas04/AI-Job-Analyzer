import streamlit as st

from app.scorer import analyze_job
from app.writer import tailor_materials
from app.parser import load_job_description_from_file, load_job_description_from_url, clean_text

# -------------------------
# Page Config
# -------------------------

st.set_page_config(page_title="AI Job Application Assistant", layout="wide")

st.title("AI Job Application Assistant")
st.write("Paste a job URL, paste a job description, or upload a .txt file")

# --------------------------
# Resume Input
# --------------------------

resume_input_mode = st.radio(
    "Choose resume input method",
    ["Use Resume File Name", "Paste Resume Text"]
)

resume_name = ""
resume_text = ""

if resume_input_mode == "Use Resume File Name":
    resume_name = st.text_input(
        "Resume file name (without .txt)",
        value="pricing_resume"
    )

elif resume_input_mode == "Paste Resume Text":
    resume_text = st.text_area(
        "Paste your full resume text here",
        height=250,
        placeholder="Paste your full resume text here..."
    )

# ---------------------------
# Input Mode Selection
# ---------------------------

input_mode = st.radio(
    "Choose job description input method",
    ["Paste Job URL", "Paste Job Description", "Upload TXT File"]
)

job_text = ""

# ---------------------------
# URL Input
# ---------------------------

if input_mode == "Paste Job URL":
    job_url = st.text_input("Enter the job URL")
    if job_url:
        try:
            with st.spinner("Extracting job description from URL..."):
                job_text = load_job_description_from_url(job_url)

            st.success("Job text extracted successfully.")

            with st.expander("Preview extracted text"):
                st.text_area(
                    "Extracted Job Text",
                    value=job_text,
                    height=250,
                    disabled=True
                )
        except Exception as e:
            st.error(f"Could not extract text from URL: {e}")

elif input_mode == "Paste Job Description":
    pasted_text = st.text_area(
        "Paste the full job description here",
        height=300
    )

    if pasted_text:
        try:
            job_text = clean_text(pasted_text)
        except Exception as e:
            st.error(f"Could not process pasted text: {e}")

# -----------------------
# File Upload Input
# -----------------------

elif input_mode == "Upload TXT File":
    uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])

    if uploaded_file is not None:
        try:
            job_text = load_job_description_from_file(uploaded_file)
            st.success("TXT file uploaded successfully.")

            with st.expander("Preview uploaded text"):
                st.text_area(
                    "Uploaded Job Text",
                    value=job_text,
                    height=250,
                    disabled=True
                )
        except Exception as e:
            st.error(f"Could not read uploaded file: {e}")

# ------------------------
# Main Button
# ------------------------

if st.button("Analyze and Tailor"):
    if not job_text.strip():
        st.warning("Please provide a job description first.")

    elif resume_input_mode == "Use Resume File Name" and not resume_name.strip():
        st.warning("Please enter a valid resume file name.")

    elif resume_input_mode == "Paste Resume Text" and not resume_text.strip():
        st.warning("Please paste your resume text.")

    else:
        try:
            with st.spinner("Analyzing job description..."):
                analysis = analyze_job(job_text)

            with st.spinner("Generating tailored output..."):
                if resume_input_mode == "Use Resume File Name":
                    tailored = tailor_materials(
                        job_description=job_text,
                        resume_name=resume_name
                    )
                else:
                    tailored = tailor_materials(
                        job_description=job_text,
                        resume_text=resume_text
                    )

            analysis_dict = analysis.model_dump()
            tailored_dict = tailored.model_dump()

            st.success("Analysis complete")

            # -----------------------------
            # Tabs
            # -----------------------------

            tab1, tab2, tab3 = st.tabs(["Summary", "Job Analysis", "Tailored Output"])

            # -----------------------------
            # Tab1: Summary
            # -----------------------------
            with tab1:
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("Job Overview")
                    st.write(f"**Company:** {analysis_dict.get('company', 'N/A')}")
                    st.write(f"**Role:** {analysis_dict.get('role', 'N/A')}")
                    st.write(f"**Location:** {analysis_dict.get('location', 'N/A')}")
                    st.write(f"**Fit Score:** {analysis_dict.get('fit_score', 'N/A')}")
                    st.write(f"**Priority:** {analysis_dict.get('priority', 'N/A')}")
                    st.write(f"**Should Apply:** {analysis_dict.get('should_apply', 'N/A')}")
                    st.write(f"**Sponsorship Risk:** {analysis_dict.get('sponsorship_risk', 'N/A')}")

                with col2:
                    st.subheader("Skills")

                    st.write("**Top Skills**")
                    for skill in analysis_dict.get("top_skills", []):
                        st.write(f"- {skill}")

                    st.write("**Missing Skills**")
                    for skill in analysis_dict.get("missing_skills", []):
                        st.write(f"- {skill}")

                st.subheader("Reasoning")
                st.write(analysis_dict.get("reasoning", ""))

                if analysis_dict.get("recommended_resume"):
                    st.subheader("Resume Recommendations")
                    st.write(analysis_dict.get("recommended_resume"))

            with tab2:
                st.json(analysis_dict)

            # -----------------------
            # Tab 3: Tailored Output
            # -----------------------
            with tab3:
                st.json(tailored_dict)

        except FileNotFoundError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"Something went wrong: {e}")