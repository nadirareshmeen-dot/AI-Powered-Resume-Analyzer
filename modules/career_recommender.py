
def recommend_career_roles(resume_skills):

    career_roles = {
        "Data Analyst": [
            "Python", "SQL", "Excel", "Power BI",
            "Tableau", "Pandas", "NumPy",
            "Statistics", "Data Visualization"
        ],

        "Data Scientist": [
            "Python", "SQL", "Machine Learning",
            "Pandas", "NumPy", "Scikit-learn",
            "Statistics", "Data Analysis"
        ],

        "Frontend Developer": [
            "HTML", "CSS", "JavaScript", "React"
        ],

        "Python Developer": [
            "Python", "Flask", "Django", "SQL"
        ],

        "Machine Learning Engineer": [
            "Python", "Machine Learning",
            "Scikit-learn", "TensorFlow",
            "PyTorch", "Deep Learning"
        ]
    }

    detected_skills = {
        skill.lower()
        for category_skills in resume_skills.values()
        for skill in category_skills
    }

    recommendations = []

    for role, required_skills in career_roles.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in detected_skills
        ]

        score = (len(matched) / len(required_skills)) * 100

        recommendations.append({
            "role": role,
            "match_percentage": round(score, 2),
            "matched_skills": matched,
            "missing_skills": [
                skill for skill in required_skills
                if skill not in matched
            ]
        })

    recommendations.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return recommendations[:3]
