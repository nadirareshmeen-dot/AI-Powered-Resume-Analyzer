
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from html import escape

from modules.job_matcher import calculate_similarity, compare_skills
from modules.skill_extracter import extract_skills, count_skills
from modules.ats_scorer import calculate_ats_score
from modules.recommendations import generate_recommendations
from modules.resume_parser import extract_resume_text
from modules.report_generator import generate_pdf_report
from modules.quality_analyzer import analyze_resume_quality
from modules.resume_improver import generate_resume_improvements
from modules.resume_comparator import compare_resumes
from modules.career_recommender import recommend_career_roles


from database.db import (
    init_db,
    save_analysis,
    get_analysis_history,
    get_dashboard_summary,
    clear_analysis_history
)

# Initialize visitor-specific analysis history
if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []


# =================================
# PAGE CONFIGURATION
# =================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

def load_css(file_name):
    with open(file_name) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css("assets/style.css")


def show_message_card(message, kind="info"):
    """Display readable status text with a fixed, high-contrast colour palette."""
    styles = {
        "success": {
            "background": "#e2f5e9",
            "text": "#14532d",
            "border": "#198754",
        },
        "warning": {
            "background": "#fff2d6",
            "text": "#754c00",
            "border": "#d99b22",
        },
        "info": {
            "background": "#e5efff",
            "text": "#193b70",
            "border": "#3975c6",
        },
    }

    
    palette = styles.get(kind, styles["info"])
    safe_message = escape(str(message))

    st.markdown(
        f"""
        <div style="
            background-color: {palette['background']} !important;
            color: {palette['text']} !important;
            border: 1px solid {palette['border']};
            border-left: 5px solid {palette['border']};
            border-radius: 10px;
            padding: 12px 16px;
            margin: 8px 0;
            opacity: 1 !important;
        ">
            <span style="color: {palette['text']} !important; opacity: 1 !important;">
                {safe_message}
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# Sidebar Navigation

st.sidebar.title("📄 AI Resume Analyzer")

st.sidebar.write("Your Career Assistant")

selected_page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Resume Analysis",
        "Resume Comparison",
        "Analysis History",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.caption("AI-Powered Resume Analyzer")

# Initialize database
init_db()

if "analysis_report" not in st.session_state:
    st.session_state.analysis_report = None


# =================================
# HOME PAGE
# =================================

if selected_page == "Home":
    st.title("🤖 AI-Powered Resume Analyzer")
    st.write(
        "Welcome! Use the navigation menu to analyze a resume, "
        "compare two resumes, or review your previous analyses."
    )

    st.divider()
    st.subheader("📊 Project Summary Dashboard")

    # Use current visitor's session history
    history = st.session_state.analysis_history

    total_resumes = len(history)

    if total_resumes > 0:
        average_ats = sum(
            record[2] for record in history
        ) / total_resumes

        average_similarity = sum(
            record[3] for record in history
        ) / total_resumes

    else:
        average_ats = 0
        average_similarity = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Resumes Analyzed",
            total_resumes
        )

    with col2:
        st.metric(
            "Average ATS Score",
            f"{average_ats:.2f}%"
        )

    with col3:
        st.metric(
            "Average Job Match",
            f"{average_similarity:.2f}%"
        )

    st.divider()

    st.subheader("What you can do")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📄 Resume Analysis")
        st.write(
            "Upload a PDF or DOCX resume, extract skills, compare it "
            "with a job description, and review ATS and resume-quality results."
        )

    with col2:
        st.markdown("### 📊 Resume Comparison")
        st.write(
            "Upload two resumes and compare their detected skills, "
            "including common and unique skills."
        )

    st.markdown("### 📚 Analysis History")
    st.write(
        "View your session's analysis records and track ATS scores."
    )

    show_message_card(
        "Choose Resume Analysis from the sidebar to get started.",
        "info"
    )



# =================================
# RESUME ANALYSIS PAGE
# =================================

if selected_page == "Resume Analysis":

    # =================================
    # APPLICATION TITLE
    # =================================

    st.title("🤖 AI-Powered Resume Analyzer")

    st.write(
        "Upload your resume to extract information "
        "and analyze your skills."
    )


    # =================================
    # RESUME UPLOADER
    # =================================

    uploaded_file = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"]
    )


    if uploaded_file is not None:

        show_message_card("Resume uploaded successfully!", "success")

        st.write("File Name:", uploaded_file.name)

        try: 

            # Extract resume text
            resume_text = extract_resume_text(uploaded_file)

            if resume_text.strip():

                show_message_card("Resume text extracted successfully!", "success")

                # Display extracted resume text
                st.subheader("Extracted Resume Content")

                st.text_area(
                    "Resume Text",
                    resume_text,
                    height=350
                )

                # =================================
                # SKILL EXTRACTION
                # =================================

                extracted_skills = extract_skills(resume_text)

                total_skills = count_skills(extracted_skills)

                st.subheader("Resume Skill Analysis")

                st.metric(
                    "Total Skills Identified",
                    total_skills
                )

                if extracted_skills:

                    for category, skills in extracted_skills.items():

                        st.write(f"### {category}")

                        st.write(", ".join(skills))

                else:

                    show_message_card("No matching skills found.", "warning")



                # =================================
                # JOB DESCRIPTION MATCHING
                # =================================

                st.divider()

                st.header("Job Description Matching")

                job_description = st.text_area(
                    "Paste the Job Description Here",
                    height=200,
                    placeholder="Enter the job requirements..."
                )

                if st.button("Analyze Job Match"):
                    st.session_state.show_analysis = True
                    st.session_state.analysis_saved = False

                if st.session_state.get("show_analysis", False):

                    if job_description.strip():

                        # Calculate similarity
                        similarity_score = calculate_similarity(
                            resume_text,
                            job_description
                        )

                        # Extract job description skills
                        job_extracted_skills = extract_skills(
                            job_description
                        )

                        # Convert categorized skills into lists
                        resume_skill_list = [
                            skill
                            for skills in extracted_skills.values()
                            for skill in skills
                        ]

                        job_skill_list = [
                            skill
                            for skills in job_extracted_skills.values()
                            for skill in skills
                        ]

                        # Compare skills
                        matched, missing = compare_skills(
                            resume_skill_list,
                            job_skill_list
                        )

                        # =================================
                        # ATS SCORE CALCULATION
                        # =================================

                        st.divider()

                        st.subheader("ATS Compatibility Score")

                        ats_results = calculate_ats_score(
                            resume_text,
                            job_description,
                            matched,
                            missing
                        )

                        st.metric(
                            "Overall ATS Score",
                            f"{ats_results['ats_score']}%"
                        )

                        st.progress(
                            int(ats_results["ats_score"])
                        )

                        # Individual scores
                        col1, col2, col3 = st.columns(3)

                        with col1:

                            st.metric(
                                "Skill Score",
                                f"{ats_results['skill_score']}%"
                            )

                        with col2:

                            st.metric(
                                "Text Similarity",
                                f"{ats_results['similarity_score']}%"
                            )

                        with col3:

                            st.metric(
                                "Section Score",
                                f"{ats_results['section_score']}%"
                            )

                        # =================================
                        # RESUME RECOMMENDATIONS
                        # =================================

                        st.divider()

                        st.subheader("AI Resume Recommendations")

                        recommendations = generate_recommendations(
                            resume_text,
                            matched,
                            missing
                        )

                        st.divider()
                        st.header("🎯 Career Role Recommendations")

                        career_recommendations = recommend_career_roles(extracted_skills)

                        for recommendation in career_recommendations:

                         st.subheader(recommendation["role"])

                         st.metric(
                           "Skill Match",
                            f'{recommendation["match_percentage"]}%'
                        )

                         st.write("**Matched Skills:**")
                         st.write(", ".join(recommendation["matched_skills"]) or "None")

                         st.write("**Skills to Develop:**")
                         st.write(", ".join(recommendation["missing_skills"]) or "None")


                        quality_results = analyze_resume_quality(resume_text)

                        st.divider()
                        st.header("📋 Resume Quality Analysis")

                        st.metric(
                           "Resume Quality Score",
                            f"{quality_results['quality_score']}%"
                        )

                        st.subheader("✅ Resume Strengths")

                        for item in quality_results["strengths"]:
                          show_message_card(item, "success")

                    
                        for item in quality_results["improvements"]:
                         show_message_card(item, "warning")

                        improvement_suggestions = generate_resume_improvements(
                                                  quality_results,
                                                   matched,
                                                   missing,
                                                  resume_text
                                                )
                        st.divider()
                        st.header("🚀 Resume Improvement Suggestions")

                        for suggestion in improvement_suggestions:
                          show_message_card(suggestion, "info") 

                        st.subheader("⚠️ Areas for Improvement")
                    
                        pdf_report = generate_pdf_report(
                           uploaded_file.name,
                           ats_results,
                           matched,
                           missing,
                           recommendations
                        )

                        st.session_state.analysis_report = pdf_report
                   

                        for index, recommendation in enumerate(
                            recommendations, start=1
                        ):

                            st.write(
                                f"**{index}.** {recommendation}"
                            )

                        # =================================
                        # SAVE ANALYSIS TO DATABASE
                        # =================================
                        if not st.session_state.get("analysis_saved", False):

                         from datetime import datetime

                         record = (
                            len(st.session_state.analysis_history) + 1,
                            uploaded_file.name,
                            ats_results["ats_score"],
                            ats_results["similarity_score"],
                            ", ".join(matched),
                            ", ".join(missing),
                           datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        )

                        st.session_state.analysis_history.append(record)

                        st.session_state.analysis_saved = True

                        show_message_card(
                        "Analysis results saved successfully!",
                        "success"
                       )
                        
                        # =================================
                        # RESUME ANALYZER DASHBOARD
                        # =================================

                        st.divider()

                        st.header("📊 Resume Analysis Dashboard")
                        # Dashboard metrics
                        col1, col2, col3, col4 = st.columns(4)

                        with col1:

                            st.metric(
                                "ATS Score",
                                f"{ats_results['ats_score']}%"
                            )

                        with col2:

                            st.metric(
                                "Matched Skills",
                                len(matched)
                            )

                        with col3:

                            st.metric(
                                "Missing Skills",
                                len(missing)
                            )

                        with col4:

                            st.metric(
                                "Similarity",
                                f"{ats_results['similarity_score']}%"
                            )

                        # =================================
                        # ATS GAUGE CHART
                        # =================================

                        st.divider()

                        st.subheader("ATS Score Visualization")

                        gauge = go.Figure(
                            go.Indicator(
                                mode="gauge+number",
                                value=ats_results["ats_score"],
                                title={"text": "ATS Compatibility"},
                                number={"suffix": "%"},
                                gauge={
                                    "axis": {"range": [0, 100]},
                                    "bar": {"color": "#16A34A"},
                                    "steps": [
                                        {
                                            "range": [0, 40],
                                            "color": "#FEE2E2"
                                        },
                                        {
                                            "range": [40, 70],
                                            "color": "#FEF3C7"
                                        },
                                        {
                                            "range": [70, 100],
                                            "color": "#DCFCE7"
                                        }
                                    ]
                                }
                            )
                        )

                        gauge.update_layout(height=300)

                        st.plotly_chart(
                            gauge,
                            width='stretch'
                        )

                        # =================================
                        # MATCHED VS MISSING SKILLS CHART
                        # =================================

                        st.subheader("Matched vs Missing Skills")

                        skill_data = {
                            "Status": [
                                "Matched Skills",
                                "Missing Skills"
                            ],
                            "Count": [
                                len(matched),
                                len(missing)
                            ]
                        }

                        fig = px.bar(
                            skill_data,
                            x="Status",
                            y="Count",
                            title="Job Skill Comparison",
                            text="Count"
                        )

                        fig.update_layout(
                            yaxis_title="Number of Skills",
                            xaxis_title="Skill Status"
                        )
 
                        st.plotly_chart(
                            fig,
                            width='stretch'
                        )

                        # =================================
                        # DETAILED SKILL REPORT
                        # =================================

                        st.subheader("Detailed Skill Report")

                        col1, col2 = st.columns(2)

                        with col1:

                            st.write("### Matched Skills")

                            if matched:

                                for skill in sorted(matched):
                                    show_message_card(skill, "success")

                            else:

                                show_message_card("No matched skills.", "info")

                        with col2:

                            st.write("### Missing Skills")

                            if missing:

                                for skill in sorted(missing):
                                    show_message_card(skill, "warning")

                            else:

                                show_message_card("No missing skills.", "success")

                    else:
                        show_message_card("Please enter a job description.", "warning")

            else:
                show_message_card("No readable text found in this resume.", "warning")

        except Exception as e:
            st.error(f"Error processing resume: {e}")

        if st.session_state.analysis_report is not None:
            st.divider()
            st.subheader("Download Your Resume Analysis Report")
            st.download_button(
                label="Download PDF Report",
                data=st.session_state.analysis_report,
                file_name="resume_analysis_report.pdf",
                mime="application/pdf"
            )

    else:
        show_message_card("Please upload your resume to get started.", "info")

# =================================
# RESUME COMPARISON PAGE
# =================================

elif selected_page == "Resume Comparison":

    # Step 14: Resume Comparison

    st.divider()
    st.header("📊 Resume Comparison")

    st.write("Upload two resumes to compare their skills.")

    resume1 = st.file_uploader(
        "Upload First Resume",
        type=["pdf", "docx"],
        key="resume_compare_1"
    )

    resume2 = st.file_uploader(
        "Upload Second Resume",
        type=["pdf", "docx"],
        key="resume_compare_2"
    )

    if st.button("Compare Resumes"):

        if resume1 is not None and resume2 is not None:

            try:
                text1 = extract_resume_text(resume1)
                text2 = extract_resume_text(resume2)

                results = compare_resumes(text1, text2)

                st.subheader("Comparison Results")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "First Resume Skills",
                        results["resume1_total_skills"]
                    )

                with col2:
                    st.metric(
                        "Second Resume Skills",
                        results["resume2_total_skills"]
                    )

                st.subheader("Common Skills")
                st.write(results["common_skills"] or "No common skills found.")

                st.subheader("Skills Unique to First Resume")
                st.write(results["unique_to_resume1"] or "None")

                st.subheader("Skills Unique to Second Resume")
                st.write(results["unique_to_resume2"] or "None")

            except Exception as e:
                st.error(f"Resume comparison failed: {e}")

        else:
            show_message_card("Please upload both resumes before comparing.", "warning")

# =================================
# ANALYSIS HISTORY PAGE
# =================================

elif selected_page == "Analysis History":

    # =================================
    # STEP 9: ANALYSIS HISTORY
    # =================================

    st.divider()

    st.header("📚 Resume Analysis History")

    if "confirm_clear_history" not in st.session_state:
        st.session_state.confirm_clear_history = False

    if st.button("Clear History"):
        st.session_state.confirm_clear_history = True

    if st.session_state.confirm_clear_history:
        show_message_card("Are you sure you want to delete all analysis history?", "warning")

        if st.button("Yes, Delete All Records"):
            st.session_state.analysis_history = []
            st.session_state.confirm_clear_history = False
            show_message_card("Analysis history cleared successfully!", "success")
            st.rerun()

        if st.button("Cancel"):
            st.session_state.confirm_clear_history = False
            st.rerun()

    history = st.session_state.analysis_history

    if history:

        st.subheader("📈 Analysis Statistics")

        total_analyses = len(history)

        average_score = sum(
            record[2] for record in history
        ) / total_analyses

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Analyses",
                total_analyses
            )

        with col2:
            st.metric(
                "Average ATS Score",
                f"{average_score:.2f}%"
            )

        import pandas as pd

        history_df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "Resume Name",
                "ATS Score",
                "Similarity Score",
                "Matched Skills",
                "Missing Skills",
                "Created At"
            ]
        )

        st.subheader("ATS Score History")

        st.line_chart(
            history_df.set_index("Created At")["ATS Score"]
        )

        st.subheader("Previous Analysis Records")

        st.dataframe(
            history_df[
                ["Resume Name", "ATS Score", "Similarity Score", "Created At"]
            ],
            width='stretch'
        )



    else:
        
        show_message_card(
            "No analysis history available yet. Upload a resume and analyze it to see your records here.",
            "info"
         )
       
# =================================
# ABOUT PROJECT PAGE
# =================================

elif selected_page == "About Project":
    st.title("ℹ️ About AI-Powered Resume Analyzer")

    st.write(
        "The AI-Powered Resume Analyzer is a Python and Streamlit application "
        "that helps users review resume content and compare it with job requirements."
    )

    st.subheader("Main Features")
    st.markdown(
        """
        - Resume text extraction from PDF and DOCX files
        - Skill extraction and categorization
        - Job-description similarity analysis
        - Matched and missing skill identification
        - Rule-based ATS compatibility scoring
        - Resume strengths and improvement suggestions
        - PDF analysis report generation
        - Comparison of two resumes
        - SQLite-based analysis history
        """
    )

    st.subheader("Technologies Used")
    st.write(
        "Python, Streamlit, scikit-learn, Plotly, SQLite, "
        "PyMuPDF, python-docx, and ReportLab."
    )

