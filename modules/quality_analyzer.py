
import re


def analyze_resume_quality(resume_text):

    text = resume_text.lower()

    improvements = []
    strengths = []

    # 1. Check email address
    email_pattern = r'[\w.-]+@[\w.-]+\.\w+'

    if re.search(email_pattern, resume_text):
        strengths.append("Email address found.")
    else:
        improvements.append("Add a valid email address.")

    # 2. Check phone number
    phone_pattern = r'\b(?:\+?\d{1,3}[-.\s]?)?\d{10}\b'

    if re.search(phone_pattern, resume_text):
        strengths.append("Phone number found.")
    else:
        improvements.append("Add a valid phone number.")

    # 3. Check important resume sections
    sections = {
        "Education": ["education", "academic background"],
        "Projects": ["projects", "project experience"],
        "Experience": [
            "experience",
            "internship",
            "work experience"
        ],
        "Skills": ["skills", "technical skills"]
    }

    for section, keywords in sections.items():

        if any(keyword in text for keyword in keywords):
            strengths.append(section + " section found.")
        else:
            improvements.append(
                "Add a dedicated " + section + " section."
            )

    # 4. Check weak action verbs
    weak_verbs = [
        "worked on",
        "helped",
        "responsible for",
        "did",
        "made",
        "good at"
    ]

    found_weak_verbs = []

    for verb in weak_verbs:
        if verb in text:
            found_weak_verbs.append(verb)

    if found_weak_verbs:
        improvements.append(
            "Replace weak phrases with stronger action verbs: "
            + ", ".join(found_weak_verbs)
        )
    else:
        strengths.append("No listed weak phrases detected.")

    # 5. Check measurable achievements
    number_pattern = r'\b\d+(?:\.\d+)?%?\b'

    if re.search(number_pattern, resume_text):
        strengths.append(
            "Numerical details or measurable results found."
        )
    else:
        improvements.append(
            "Add measurable achievements using numbers or percentages."
        )

    # 6. Calculate quality score
    total_checks = 8
    passed_checks = len(strengths)

    quality_score = round(
        (passed_checks / total_checks) * 100, 2
    )

    return {
        "quality_score": quality_score,
        "strengths": strengths,
        "improvements": improvements
    }
