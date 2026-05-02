import re

EMAIL_REGEX = r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+"
PHONE_REGEX = r"\+?\d[\d\s-]{8,15}"

SKILLS = ["python", "java", "aws", "sql", "docker"]

def extract_email(text):
    match = re.findall(EMAIL_REGEX, text)
    return match[0] if match else None

def extract_phone(text):
    match = re.findall(PHONE_REGEX, text)
    return match[0] if match else None

def extract_skills(text):
    t = text.lower()
    return list(set([s for s in SKILLS if s in t]))

def extract_name(text):
    return text.split("\n")[0]

def parse(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text)
    }