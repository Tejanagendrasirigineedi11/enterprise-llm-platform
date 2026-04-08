"""
AWS S3 Model Storage Utility
-----------------------------
Upload your fine-tuned model to S3 so it can be shared across
deployments, downloaded at container startup, or versioned.

Usage:
    # Upload fine-tuned model to S3
    python aws/s3_model_store.py upload

    # Download model from S3 before starting the app
    python aws/s3_model_store.py download
"""

import os
import sys
import boto3
from pathlib import Path

S3_BUCKET = os.environ.get("S3_MODEL_BUCKET", "enterprise-llm-models")
S3_PREFIX = "finetuned-model/"
LOCAL_MODEL_PATH = "finetuned-model"
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

s3 = boto3.client("s3", region_name=AWS_REGION)


def upload_model():
    """Upload all files in LOCAL_MODEL_PATH to S3."""
    model_dir = Path(LOCAL_MODEL_PATH)
    if not model_dir.exists():
        print(f"ERROR: '{LOCAL_MODEL_PATH}' not found. Run training/finetune.py first.")
        sys.exit(1)

    files = list(model_dir.rglob("*"))
    print(f"Uploading {len(files)} files to s3://{S3_BUCKET}/{S3_PREFIX} ...")

    for file_path in files:
        if file_path.is_file():
            s3_key = S3_PREFIX + str(file_path.relative_to(LOCAL_MODEL_PATH))
            print(f"  Uploading {file_path} → s3://{S3_BUCKET}/{s3_key}")
            s3.upload_file(str(file_path), S3_BUCKET, s3_key)

    print("Upload complete!")


def download_model():
    """Download fine-tuned model from S3 to LOCAL_MODEL_PATH."""
    print(f"Downloading model from s3://{S3_BUCKET}/{S3_PREFIX} ...")

    paginator = s3.get_paginator("list_objects_v2")
    pages = paginator.paginate(Bucket=S3_BUCKET, Prefix=S3_PREFIX)

    downloaded = 0
    for page in pages:
        for obj in page.get("Contents", []):
            s3_key = obj["Key"]
            relative = s3_key[len(S3_PREFIX):]
            if not relative:
                continue
            local_path = Path(LOCAL_MODEL_PATH) / relative
            local_path.parent.mkdir(parents=True, exist_ok=True)
            print(f"  Downloading {s3_key} → {local_path}")
            s3.download_file(S3_BUCKET, s3_key, str(local_path))
            downloaded += 1

    if downloaded == 0:
        print("No model files found in S3. Upload the model first.")
    else:
        print(f"Downloaded {downloaded} files to '{LOCAL_MODEL_PATH}'.")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "help"
    if cmd == "upload":
        upload_model()
    elif cmd == "download":
        download_model()
    else:
        print("Usage: python aws/s3_model_store.py [upload|download]")
