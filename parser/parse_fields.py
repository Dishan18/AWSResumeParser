import re

EMAIL_REGEX = r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+"
PHONE_REGEX = r"\+?\d[\d\s\-]{8,}\d"

COMMON_SKILLS = [
    "python","java","c++","sql","docker","kafka","spark",
    "react","node","aws","fastapi","mongodb","postgresql",
    "tensorflow","pytorch","redis","linux","microservices"
]

def extract_email(text):
    m = re.findall(EMAIL_REGEX, text)
    return m[0] if m else None

def extract_phone(text):
    m = re.findall(PHONE_REGEX, text)
    return m[0] if m else None

def extract_name(text):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for line in lines[:5]:
        if len(line.split()) <= 4 and "@" not in line:
            return line
    return None

def split_sections(text):
    sections = {}
    current = "general"

    for line in text.split("\n"):
        l = line.lower()

        if "education" in l:
            current = "education"
        elif "skill" in l:
            current = "skills"
        elif "project" in l:
            current = "projects"
        elif "experience" in l:
            current = "experience"

        sections.setdefault(current, []).append(line.strip())

    return sections

def extract_skills(text):
    words = set(re.findall(r"[a-zA-Z]+", text.lower()))
    return [w for w in words if w in COMMON_SKILLS]

def extract_projects(sections):
    proj = sections.get("projects", []) + sections.get("experience", [])
    items = []

    for line in proj:
        if line.startswith(("•", "-", "–")):
            clean = line[1:].strip()
            if len(clean) > 20:
                items.append(clean)

    return items[:10] if items else None

def extract_education(sections):
    edu = sections.get("education", [])
    return " ".join(edu[:10]) if edu else None

def parse(text):
    sections = split_sections(text)

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "projects": extract_projects(sections),
        "education": extract_education(sections),
    }