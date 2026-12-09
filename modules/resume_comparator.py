
from modules.skill_extracter import extract_skills, count_skills


def compare_resumes(resume1_text, resume2_text):

    skills1 = extract_skills(resume1_text)
    skills2 = extract_skills(resume2_text)

    set1 = {
        skill
        for skills in skills1.values()
        for skill in skills
    }

    set2 = {
        skill
        for skills in skills2.values()
        for skill in skills
    }

    common_skills = set1.intersection(set2)

    unique_to_resume1 = set1 - set2

    unique_to_resume2 = set2 - set1

    return {
        "resume1_total_skills": len(set1),
        "resume2_total_skills": len(set2),
        "common_skills": sorted(common_skills),
        "unique_to_resume1": sorted(unique_to_resume1),
        "unique_to_resume2": sorted(unique_to_resume2)
    }
