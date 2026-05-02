import json
import boto3
import uuid
import os

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['TABLE_NAME'])

def lambda_handler(event, context):
    try:
        record = event['Records'][0]
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']

        print(f"Received file: {key} from {bucket}")

        item = {
            "id": str(uuid.uuid4()),
            "file_name": key,
            "status": "uploaded"
        }

        table.put_item(Item=item)

        return {"statusCode": 200}

    except Exception as e:
        print(str(e))
        return {"statusCode": 500}