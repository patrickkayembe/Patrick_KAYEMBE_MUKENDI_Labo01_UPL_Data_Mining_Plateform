"""Teste la disponibilité de MinIO et la présence des trois buckets requis."""
import os
import sys
from pathlib import Path

import boto3
from botocore.client import Config
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

REQUIRED = {
    "upl-bronze": "Raw / Landing",
    "upl-silver": "Cleaned / Standardized",
    "upl-gold": "Curated / Analytics-ready",
}

print("========== TEST MINIO ==========")
print("Endpoint :", os.getenv("MINIO_ENDPOINT"))

try:
    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("MINIO_ENDPOINT"),
        aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
        aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
        config=Config(signature_version="s3v4"),
        region_name="us-east-1",
    )
    found = {b["Name"] for b in s3.list_buckets()["Buckets"]}
except Exception as e:
    print("[ECHEC] MinIO injoignable :", e)
    sys.exit(1)

missing = 0
for name, layer in REQUIRED.items():
    if name in found:
        print(f"[OK]       {name:<11} -> {layer}")
    else:
        print(f"[MANQUANT] {name:<11} -> {layer}")
        missing += 1

print("Résultat :", "SUCCES" if missing == 0 else f"ECHEC ({missing} bucket(s) manquant(s))")
sys.exit(0 if missing == 0 else 1)
