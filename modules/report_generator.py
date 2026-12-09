
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(
    resume_name,
    ats_results,
    matched_skills,
    missing_skills,
    recommendations
):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "AI-Powered Resume Analysis Report",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"Resume Name: {escape(str(resume_name))}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("ATS Score Details", styles["Heading2"])
    )

    score_data = [
        ["Metric", "Score"],
        ["Overall ATS Score", f"{ats_results['ats_score']}%"],
        ["Skill Score", f"{ats_results['skill_score']}%"],
        ["Similarity Score", f"{ats_results['similarity_score']}%"],
        ["Section Score", f"{ats_results['section_score']}%"]
    ]

    table = Table(score_data, colWidths=[250, 150])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(table)
    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Matched Skills", styles["Heading2"])
    )

    story.append(
        Paragraph(
            escape(", ".join(matched_skills) or "None"),
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("Missing Skills", styles["Heading2"])
    )

    story.append(
        Paragraph(
            escape(", ".join(missing_skills) or "None"),
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("Recommendations", styles["Heading2"])
    )

    for recommendation in recommendations:
        story.append(
            Paragraph(
                "• " + escape(str(recommendation)),
                styles["Normal"]
            )
        )
        story.append(Spacer(1, 8))

    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()
