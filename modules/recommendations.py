
def generate_recommendations(
    resume_text,
    matched_skills,
    missing_skills
):

    recommendations = []

    # 1. Recommendations for missing skills
    if missing_skills:

        recommendations.append(
            "Consider learning and practicing these "
            "job-related skills: "
            + ", ".join(missing_skills)
            + ". Add them to your resume only after "
            "gaining relevant knowledge or experience."
        )

    else:

        recommendations.append(
            "Your resume includes all the skills "
            "identified in the job description."
        )

    # 2. Project recommendations
    if "projects" not in resume_text.lower():

        recommendations.append(
            "Add a Projects section to showcase "
            "your practical technical knowledge."
        )

    # 3. Experience recommendations
    if "experience" not in resume_text.lower():

        recommendations.append(
            "Include relevant internship, training, "
            "or practical experience if available."
        )

    # 4. Skills section recommendation
    if "skills" not in resume_text.lower():

        recommendations.append(
            "Create a dedicated Technical Skills "
            "section in your resume."
        )

    # 5. Resume improvement suggestions
    recommendations.append(
        "Use strong action verbs such as Developed, "
        "Analyzed, Designed and Implemented."
    )

    recommendations.append(
        "Include measurable results in your project "
        "descriptions wherever possible."
    )

    recommendations.append(
        "Keep your resume formatting consistent "
        "and easy to read."
    )

    # 6. Matched skills recommendation
    if matched_skills:

        recommendations.append(
            "Highlight your matching skills prominently: "
            + ", ".join(matched_skills)
            + "."
        )

    return recommendations
