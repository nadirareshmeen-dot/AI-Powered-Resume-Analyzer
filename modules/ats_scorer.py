
from modules.job_matcher import calculate_similarity


def calculate_ats_score(
    resume_text,
    job_description,
    matched_skills,
    missing_skills
):

    # 1. Calculate skill coverage
    total_skills = len(matched_skills) + len(missing_skills)

    if total_skills > 0:
        skill_score = (
            len(matched_skills) / total_skills
        ) * 100
    else:
        skill_score = 0

    # 2. Calculate text similarity
    similarity_score = calculate_similarity(
        resume_text,
        job_description
    )

    # 3. Check resume section completeness
    sections = {
        "Contact": ["email", "phone", "contact"],
        "Education": ["education", "degree", "university"],
        "Experience": ["experience", "internship", "employment"],
        "Skills": ["skills", "technical skills"],
        "Projects": ["projects", "project"]
    }

    resume_lower = resume_text.lower()

    sections_found = 0

    for keywords in sections.values():

        if any(keyword in resume_lower for keyword in keywords):
            sections_found += 1

    section_score = (
        sections_found / len(sections)
    ) * 100

    # 4. Calculate final ATS score
    ats_score = (
        skill_score * 0.70
        + similarity_score * 0.20
        + section_score * 0.10
    )

    return {
        "ats_score": round(ats_score, 2),
        "skill_score": round(skill_score, 2),
        "similarity_score": round(similarity_score, 2),
        "section_score": round(section_score, 2)
    }
