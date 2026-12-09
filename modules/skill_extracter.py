

import re

SKILL_DATABASE = {
    "Programming Languages": {
        "Python": ["python"],
        "Java": ["java"],
        "JavaScript": ["javascript", "js"],
        "R": ["r programming"],
        "C++": ["c++"]
    },

    "Data Analysis": {
        "SQL": ["sql", "structured query language"],
        "Excel": ["excel", "ms excel", "microsoft excel"],
        "Advanced Excel": ["advanced excel"],
        "Pandas": ["pandas"],
        "NumPy": ["numpy"],
        "Matplotlib": ["matplotlib"],
        "Seaborn": ["seaborn"],
        "Plotly": ["plotly"],
        "Statistics": ["statistics", "statistical analysis"],
        "Exploratory Data Analysis": ["eda", "exploratory data analysis"],
        "Data Cleaning": ["data cleaning"],
        "Data Visualization": ["data visualization"],
        "Data Analysis": ["data analysis"]
    },

    "Business Intelligence": {
        "Power BI": ["power bi", "powerbi"],
        "Tableau": ["tableau"],
        "DAX": ["dax"],
        "Power Query": ["power query"],
        "Dashboard Development": ["dashboard development", "dashboards"]
    },

    "Databases": {
        "MySQL": ["mysql"],
        "PostgreSQL": ["postgresql", "postgres"],
        "SQLite": ["sqlite"],
        "MongoDB": ["mongodb"]
    },

    "Machine Learning": {
        "Machine Learning": ["machine learning", "ml"],
        "Deep Learning": ["deep learning"],
        "Scikit-learn": ["scikit-learn", "sklearn"],
        "TensorFlow": ["tensorflow"],
        "PyTorch": ["pytorch"],
        "NLP": ["nlp", "natural language processing"]
    },

    "Web Development": {
        "HTML": ["html"],
        "CSS": ["css"],
        "React": ["react"],
        "Flask": ["flask"],
        "Django": ["django"]
    },

    "Soft Skills": {
        "Communication": ["communication"],
        "Leadership": ["leadership"],
        "Problem Solving": ["problem solving"],
        "Teamwork": ["teamwork"],
        "Critical Thinking": ["critical thinking"]
    }
}


def extract_skills(resume_text):

    extracted_skills = {}

    for category, skills in SKILL_DATABASE.items():

        matched_skills = []

        for skill, aliases in skills.items():

            for alias in aliases:

                pattern = (
                    r"(?<!\w)"
                    + re.escape(alias)
                    + r"(?!\w)"
                )

                if re.search(
                    pattern,
                    resume_text,
                    re.IGNORECASE
                ):
                    matched_skills.append(skill)
                    break

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def count_skills(extracted_skills):

    total = 0

    for skills in extracted_skills.values():
        total += len(skills)

    return total
