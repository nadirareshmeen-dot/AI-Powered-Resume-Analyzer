
import sqlite3
import json
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "resume_analyzer.db"


# Create database and table
def init_db():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resume_analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_name TEXT,
            ats_score REAL,
            similarity_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


# Save resume analysis
def save_analysis(
    resume_name,
    ats_score,
    similarity_score,
    matched_skills,
    missing_skills
):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO resume_analysis (
            resume_name,
            ats_score,
            similarity_score,
            matched_skills,
            missing_skills
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        resume_name,
        ats_score,
        similarity_score,
        json.dumps(matched_skills),
        json.dumps(missing_skills)
    ))

    conn.commit()
    conn.close()


# Retrieve analysis history
def get_analysis_history():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM resume_analysis
        ORDER BY created_at DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records

def clear_analysis_history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM resume_analysis")

    conn.commit()
    conn.close()

def get_dashboard_summary():

     conn = sqlite3.connect(DB_PATH)
     cursor = conn.cursor()

     cursor.execute("""
        SELECT
            COUNT(*),
            AVG(ats_score),
            AVG(similarity_score)
        FROM resume_analysis
    """)

     result = cursor.fetchone()

     conn.close()

     return {
        "total_resumes": result[0] or 0,
        "average_ats": round(result[1] or 0, 2),
        "average_similarity": round(result[2] or 0, 2)
    }