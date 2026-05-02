import json
import boto3
import uuid
import os

from parser.extract_text import extract_text
from parser.parse_fields import parse

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])

def lambda_handler(event, context):
    try:
        record = event['Records'][0]
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        file_path = f"/tmp/{key.split('/')[-1]}"
        s3.download_file(bucket, key, file_path)

        text = extract_text(file_path)
        parsed = parse(text)

        item = {
            "id": str(uuid.uuid4()),
            "file_name": key,
            "status": "processed",
            **parsed
        }

        table.put_item(Item=item)

        return {"statusCode": 200}

    except Exception as e:
        print(str(e))
        return {"statusCode": 500}