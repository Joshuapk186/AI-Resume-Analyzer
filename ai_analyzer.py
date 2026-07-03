import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_resume(resume, job):

    prompt = f"""
You are an ATS Resume Analyzer.

Resume:
{resume}

Job Description:
{job}

Return ONLY valid JSON.

Example:

{{
    "score": 85,
    "matching_skills": [
        "Python",
        "SQL",
        "Git"
    ],
    "missing_skills": [
        "Docker",
        "AWS"
    ],
    "strengths": [
        "Strong Python knowledge",
        "Good projects"
    ],
    "weaknesses": [
        "No cloud experience"
    ],
    "suggestions": [
        "Learn Docker",
        "Add AWS certification"
    ]
}}

Do not include markdown.
Do not include ```json.
Only output valid JSON.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    text = response.choices[0].message.content

    return json.loads(text)