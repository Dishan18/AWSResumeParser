TECH_KEYWORDS = [
    "python","docker","kafka","fastapi",
    "aws","microservices","sql","spark"
]

def extract_overlap(resume_text, jd_text):
    text = resume_text.lower()

    matched = [k for k in TECH_KEYWORDS if k in text]
    missing = [k for k in TECH_KEYWORDS if k not in text]

    return matched, missing