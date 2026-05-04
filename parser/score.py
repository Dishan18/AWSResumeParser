def score_resume(parsed, text):
    score = 0
    t = text.lower()

    skills = parsed.get("skills") or []
    score += min(len(skills) * 6, 30)

    if parsed.get("projects"):
        score += 25

    if "%" in text or "improved" in t or "reduced" in t:
        score += 15

    if "experience" in t:
        score += 15

    if "university" in t or "degree" in t:
        score += 10

    advanced = ["docker","kafka","microservices","aws"]
    score += sum(5 for k in advanced if k in t)

    return min(score, 100)