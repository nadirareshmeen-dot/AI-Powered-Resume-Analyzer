
def generate_resume_improvements(
    quality_results,
    matched_skills,
    missing_skills,
    resume_text
):
    suggestions = []

    # 1. Improve missing sections
    for improvement in quality_results["improvements"]:
        suggestions.append(improvement)

    # 2. Improve action verbs
    suggestions.append(
        "Use strong action verbs such as "
        "Developed, Analyzed, Implemented, "
        "Designed and Optimized."
    )

    # 3. Add measurable achievements
    if not any(char.isdigit() for char in resume_text):
        suggestions.append(
            "Add measurable achievements using "
            "numbers, percentages or project results."
        )

    # 4. Highlight matched skills
    if matched_skills:
        suggestions.append(
            "Highlight these job-relevant skills: "
            + ", ".join(matched_skills)
        )

    # 5. Learn missing skills
    if missing_skills:
        suggestions.append(
            "Consider learning these missing skills: "
            + ", ".join(missing_skills)
            + ". Add them to your resume only after "
            "gaining relevant knowledge or experience."
        )

    # 6. Improve resume formatting
    suggestions.append(
        "Use clear headings, bullet points and "
        "consistent formatting throughout your resume."
    )

    return suggestions
