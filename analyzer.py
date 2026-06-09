import re

def extract_skills(text):

    skills_database = [
        "python",
        "java",
        "c",
        "c++",
        "javascript",
        "html",
        "css",
        "sql",
        "mysql",
        "aws",
        "azure",
        "docker",
        "kubernetes",
        "linux",
        "cybersecurity",
        "networking",
        "react",
        "nodejs",
        "machine learning"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_database:

        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_score(resume_skills, jd_skills):

    matched = list(
        set(resume_skills)
        .intersection(set(jd_skills))
    )

    if len(jd_skills) == 0:
        return 0, []

    score = (
        len(matched)
        / len(jd_skills)
    ) * 100

    missing = list(
        set(jd_skills)
        - set(resume_skills)
    )

    return round(score, 2), missing