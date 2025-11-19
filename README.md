# L4 Lambda Demo (standalone)

This repository presents how to Deploy an AWS Lambda function" as a standalone Python project:
- deploying two sample Lambda functions (audio -> Transcribe, JSON -> Bedrock summarisation)
- wiring S3 triggers to those Lambdas
- uploading sample assets and reading results

Repository layout
- main.py — entrypoint that deploys functions and triggers, uploads assets, downloads results
- helpers/ — helper modules used by main.py
  - Display_Helper.py
  - Lambda_Helper.py
  - S3_Helper.py
- lambda-functions/ — sample Lambda handlers to deploy
  - lambda-function-audio.py
  - lambda-function-json.py
- assets/
  - dialog.mp3
  - demo-transcript.json
  - prompt_template.txt
- pyproject.toml, uv.lock — dependency metadata
- l4_lambda_demo.egg-info/ — packaging metadata

Requirements
- AWS credentials configured (env vars, credential file, or AWS CLI configured)
- Python 3.10+ (project uses Python 3.11 in helpers)
- Optional: uv (for the uv workflow)

Environment variables used by the project
- L4_S3_BUCKET — S3 bucket used for text transcripts / results
- LEARNERS3BUCKETNAMEAUDIO — S3 bucket used for audio files
- LAMBDALAYERVERSIONARN — (required by Lambda_Helper when creating function) ARN of a Lambda layer to include
- Standard AWS env vars (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION) or configured profile

Quick start (Windows, venv)
1. python -m venv venv
2. .\venv\Scripts\activate
3. pip install boto3 jinja2
4. Set environment variables (example PowerShell):
   $env:L4_S3_BUCKET="your-text-bucket"
   $env:LEARNERS3BUCKETNAMEAUDIO="your-audio-bucket"
   $env:LAMBDALAYERVERSIONARN="arn:aws:lambda:...:layer:your-layer:1"
5. Run:
   python main.py

Notes
- main.py by default calls create_text_lamdba(). To deploy the audio flow, change the last line to call create_audio_lambda() or invoke that function manually.
- The scripts will create and modify AWS resources (IAM role, Lambda, S3 notifications). Inspect and tighten policies and names before using in production.
- The project assumes the IAM role name/ARN pattern used in Lambda_Helper. Adjust role_arn, function names, regions and layer ARNs as needed.
- Outputs (e.g. results.txt) are written to the configured S3 buckets and downloaded locally by the script.

Caveats
- Running the demo may incur AWS charges. Delete created resources when finished.
- Ensure you have permission to create IAM roles, Lambda functions and S3 notification configurations.

If you want a requirements file:
pip freeze > requirements.txt (after installing deps) — then others can pip install -r requirements.txt.

