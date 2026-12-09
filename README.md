# 🤖 AI-Powered Resume Analyzer

An intelligent resume analysis application built using Python and Streamlit. It helps users evaluate their resumes, identify skill gaps, compare resumes with job descriptions, and receive career recommendations.

## 📌 Project Overview

The AI-Powered Resume Analyzer is designed to simplify the resume evaluation process. Users can upload PDF or DOCX resumes and receive insights into their resume quality, ATS score, detected skills, and suitability for different career roles.

## ✨ Features

- **Resume Parsing:** Extract text from PDF and DOCX files.
- **Skill Extraction:** Identify technical skills from uploaded resumes.
- **Job Description Matching:** Compare resume content with job descriptions.
- **ATS Score:** Calculate a resume score based on skills, similarity, and resume sections.
- **Resume Quality Analysis:** Evaluate resume quality.
- **AI Resume Recommendations:** Generate suggestions for improving resumes using rule-based logic.
- **Career Role Recommendations:** Recommend suitable career roles based on detected skills.
- **Resume Comparison:** Compare two resumes and identify common and unique skills.
- **Analysis History:** Store and review previous resume analyses.
- **PDF Report Generation:** Download resume analysis reports.
- **Project Summary Dashboard:** Display total resumes analyzed and average scores.

## 📸 Application Screenshots

### Home Dashboard
![Home Dashboard](screenshots/home.png)

### Resume Analysis
![Resume Analysis](screenshots/resume_analysis.png)

### ATS score analysis
![ATS Analysis](screenshots/score.png)

### Career Role Recommendations
![Career Recommendations](screenshots/career_recommend.png)

### Resume Comparison
![Resume Comparison](screenshots/resume_comparison.png)

### Analysis History
![Analysis History](screenshots/analysis_history.png)


## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- SQLite
- HTML
- CSS

## 📂 Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── modules/
│   ├── resume_parser.py
│   ├── skill_extracter.py
│   ├── job_matcher.py
│   ├── ats_scorer.py
│   ├── recommendations.py
│   ├── quality_analyzer.py
│   ├── resume_improver.py
│   ├── resume_comparator.py
│   └── career_recommender.py
│
├── database/
│   └── db.py
│
├── assets/
│   └── style.css
│
├── uploads/
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nadirareshmeen-dot
```

### 2. Open the project folder

```bash
cd AI_Resume_Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objective

The main objective is to develop a user-friendly resume analysis system that helps job seekers understand their resume strengths, identify missing skills, and improve their career readiness.

## 🔮 Future Enhancements

- Integration with advanced NLP models.
- Support for additional resume formats.
- Online deployment.
- Enhanced job recommendation capabilities.

## 👩‍💻 Author

**Nadira mohammed**

B.Tech – Artificial Intelligence and Data Science

Interested in Data Analytics, Python, Machine Learning and AI.

---

⭐ If you find this project useful, consider giving it a star!
