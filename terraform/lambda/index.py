import os
import boto3
from urllib.parse import unquote_plus

DEST_BUCKET = os.environ.get("DEST_BUCKET", "s3-finish")

def _s3():
    endpoint = os.environ.get("LOCALSTACK_ENDPOINT_URL")
    if not endpoint:
        host = os.environ.get("LOCALSTACK_HOSTNAME", "localhost")
        endpoint = f"http://{host}:4566"
    return boto3.client("s3", endpoint_url=endpoint)

def handler(event, context):
    s3 = _s3()

    rec = event["Records"][0]
    src_bucket = rec["s3"]["bucket"]["name"]
    key = unquote_plus(rec["s3"]["object"]["key"])

    s3.copy_object(
        Bucket=DEST_BUCKET,
        CopySource={"Bucket": src_bucket, "Key": key},
        Key=key,
    )

    return {"ok": True, "from": f"{src_bucket}/{key}", "to": f"{DEST_BUCKET}/{key}"}
