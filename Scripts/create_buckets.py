"""Crée les trois buckets du Data Lake (Bronze, Silver, Gold) dans MinIO."""
import os
from pathlib import Path

import boto3
from botocore.client import Config
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

BUCKETS = ["upl-bronze", "upl-silver", "upl-gold"]

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("MINIO_ENDPOINT"),
    aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)

existing = {b["Name"] for b in s3.list_buckets()["Buckets"]}
for name in BUCKETS:
    if name in existing:
        print(f"[EXISTE] {name}")
    else:
        s3.create_bucket(Bucket=name)
        print(f"[CREE]   {name}")
