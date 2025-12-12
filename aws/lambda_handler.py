import json, boto3, uuid
from datetime import datetime

s3 = boto3.client('s3')
RAW_BUCKET = "scn-notes-raw"

def lambda_handler(event, context):
    # event expected: {"note": { ... }}
    note = event.get("note") or event
    note_id = str(uuid.uuid4())
    date_prefix = datetime.utcnow().strftime("%Y/%m/%d")
    key = f"{date_prefix}/{note_id}.json"

    s3.put_object(Bucket=RAW_BUCKET, Key=key, Body=json.dumps(note), ContentType="application/json")
    return {"status":"ok","s3_key": key}
