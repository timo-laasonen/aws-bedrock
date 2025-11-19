import os
import json
import pathlib
from helpers import s3_helper, lambda_helper, display_helper

# Config (change as needed)
BUCKET_NAME_TEXT = os.environ["L4_S3_BUCKET"]
BUCKET_NAME_AUDIO = os.environ['LEARNERS3BUCKETNAMEAUDIO']

def create_audio_lambda():
    print("\n=== Deploying Audio Lambda Function ===")
    lambda_helper.lambda_environ_variables = {'S3BUCKETNAMETEXT' : BUCKET_NAME_TEXT}
    lambda_helper.deploy_function(["/lambda-functions/lambda_function-audio.py"], function_name="LambdaFunctionTranscribe")

    print("\n=== Configuring S3 Trigger for Audio Function ===")
    lambda_helper.filter_rules_suffix = "mp3"
    lambda_helper.add_lambda_trigger(BUCKET_NAME_AUDIO, function_name="LambdaFunctionTranscribe")

    print("\n=== Uploading audio file ===")
    s3_helper.upload_file(BUCKET_NAME_AUDIO, 'assets/dialog.mp3')

    print("\n=== Listing bucket contents ===")
    s3_helper.list_objects(BUCKET_NAME_AUDIO)

    print("\n=== Downloading results.txt ===")
    s3_helper.download_object(BUCKET_NAME_AUDIO, 'results.txt')

    print("\n=== Displaying results.txt ===")
    display_helper.text_file('results.txt')

    print("\n=== Done ===")


def create_text_lamdba():
    print("\n=== Deploying Lambda Function ===")
    lambda_helper.deploy_function(
        ["lambda-functions/lambda_function-json.py", "assets/prompt_template.txt"],
        function_name="LambdaFunctionSummarize"
    )

    print("\n=== Configuring S3 Trigger ===")
    lambda_helper.filter_rules_suffix = "json"
    lambda_helper.add_lambda_trigger(BUCKET_NAME_TEXT)

    print("\n=== Uploading transcript ===")
    s3_helper.upload_file(BUCKET_NAME_TEXT, "demo-transcript.json")

    print("\n=== Listing bucket contents ===")
    s3_helper.list_objects(BUCKET_NAME_TEXT)

    print("\n=== Downloading results.txt ===")
    s3_helper.download_object(BUCKET_NAME_TEXT, "results.txt")

    print("\n=== Displaying results.txt ===")
    display_helper.text_file("results.txt")

    print("\n=== Done ===")


if __name__ == "__main__":
    create_text_lamdba()

# or for audio lambda use create_audio_lambda()
