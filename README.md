# L4 Lambda Demo (standalone)

This project reproduces the Jupyter notebook "Lesson 4: Deploy an AWS Lambda function"
as a standalone Python project.

Pre-requisites:
- AWS credentials configured (env vars or ~/.aws/credentials)
- Python 3.10+
- uv (optional): `pip install uv`

Quick start (uv):
1. uv init l4-lambda-demo
2. uv add boto3 requests
3. uv run src/l4_lambda_demo/main.py

Or with venv:
1. python -m venv venv; source venv/bin/activate
2. pip install -r requirements.txt  # or pip install boto3 requests
3. python src/l4_lambda_demo/main.py

Caveats:
- This script creates AWS resources (S3 bucket, IAM role, Lambda). Delete them manually when done.
- Inspect / tighten the IAM policy before running in production.

