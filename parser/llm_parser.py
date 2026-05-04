import os
import json
import requests

API_KEY = os.environ["OPENROUTER_API_KEY"]

def safe_json_load(content):
    try:
        return json.loads(content)
    except:
        try:
            content = content.replace("'", '"')
            return json.loads(content)
        except:
            return {}

def extract_structured_data(text):
    prompt = f"""
You are a resume parser.

Return STRICT JSON ONLY.

Schema:
{{
  "name": string,
  "email": string,
  "phone": string,
  "skills": [string],
  "education": string,
  "projects": [string]
}}

Rules:
- No explanation
- No markdown
- Extract real values only
- Projects = bullet achievements / work
- Skills = technologies only
- If missing → null or []

Resume:
{text}
"""

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "google/gemma-3-27b-it:free",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0
            },
            timeout=20
        )

        data = response.json()
        content = data["choices"][0]["message"]["content"].strip()

        if content.startswith("```"):
            content = content.split("```")[1]

        return safe_json_load(content)

    except Exception as e:
        print("LLM ERROR:", str(e))
        return {}