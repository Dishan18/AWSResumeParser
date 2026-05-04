import json
import boto3
import uuid
import os

from parser.extract_text import extract_text
from parser.parse_fields import parse
from parser.score import score_resume
from parser.llm_parser import extract_structured_data
from parser.jd_match import extract_overlap

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])

JD_TEXT = """
Looking for backend engineer with Python, Docker, Kafka,
FastAPI, AWS, microservices, SQL.
"""

def merge(llm, fallback):
    result = {}

    for key in ["name","email","phone","education"]:
        result[key] = llm.get(key) or fallback.get(key)

    result["skills"] = llm.get("skills") or fallback.get("skills")
    result["projects"] = llm.get("projects") or fallback.get("projects")

    return result


def lambda_handler(event, context):
    try:
        record = event['Records'][0]
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        path = f"/tmp/{key.split('/')[-1]}"
        s3.download_file(bucket, key, path)

        text = extract_text(path)

        llm_data = extract_structured_data(text)
        fallback = parse(text)

        if not llm_data:
            print("LLM failed, using fallback")

        parsed = merge(llm_data, fallback)

        score = score_resume(parsed, text)

        matched, missing = extract_overlap(text, JD_TEXT)
        jd_score = int(len(matched) / len(matched + missing) * 100) if (matched or missing) else 0

        item = {
            "id": str(uuid.uuid4()),
            "file_name": key,
            "status": "processed",
            "score": score,
            "jd_score": jd_score,
            "matched_keywords": matched,
            "missing_keywords": missing,
            **parsed
        }

        table.put_item(Item=item)

        return {"statusCode": 200}

    except Exception as e:
        print("ERROR:", str(e))
        return {"statusCode": 500}