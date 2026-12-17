import boto3
from datetime import datetime, timezone

REGION = "us-east-1"
BUCKET = "basic-mlops-339712951007"
ROLE = "arn:aws:iam::339712951007:role/LabRole"

IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-xgboost:1.7-1"
)

sm = boto3.client("sagemaker", region_name=REGION)

with open(".training-job-name") as f:
    training_job = f.read().strip()

with open(".processing-job-name") as f:
    processing_job = f.read().strip()

training = sm.describe_training_job(
    TrainingJobName=training_job
)

if training["TrainingJobStatus"] != "Completed":
    raise ValueError("Training Job is not completed")

model_uri = training["ModelArtifacts"]["S3ModelArtifacts"]

base = f"s3://{BUCKET}"
processed = f"{base}/processed-data/{processing_job}"

job_name = "basic-mlops-eval-" + datetime.now(
    timezone.utc
).strftime("%Y%m%d-%H%M%S")

output = f"{base}/evaluation/{job_name}"

def processing_input(name, uri, local):
    return {
        "InputName": name,
        "S3Input": {
            "S3Uri": uri,
            "LocalPath": local,
            "S3DataType": "S3Prefix",
            "S3InputMode": "File"
        }
    }

response = sm.create_processing_job(
    ProcessingJobName=job_name,
    RoleArn=ROLE,

    AppSpecification={
        "ImageUri": IMAGE,
        "ContainerEntrypoint": [
            "python3",
            "/opt/ml/processing/input/code/evaluate.py"
        ]
    },

    ProcessingResources={
        "ClusterConfig": {
            "InstanceCount": 1,
            "InstanceType": "ml.m5.large",
            "VolumeSizeInGB": 10
        }
    },

    ProcessingInputs=[
        processing_input(
            "code",
            f"{base}/scripts/evaluate.py",
            "/opt/ml/processing/input/code"
        ),
        processing_input(
            "model",
            model_uri,
            "/opt/ml/processing/input/model"
        ),
        processing_input(
            "test-input",
            f"{processed}/test/test.csv",
            "/opt/ml/processing/input/test"
        ),
        processing_input(
            "train-input",
            f"{processed}/train/train.csv",
            "/opt/ml/processing/input/train"
        )
    ],

    ProcessingOutputConfig={
        "Outputs": [
            {
                "OutputName": "evaluation",
                "S3Output": {
                    "S3Uri": output,
                    "LocalPath":
                        "/opt/ml/processing/output/evaluation",
                    "S3UploadMode": "EndOfJob"
                }
            }
        ]
    },

    StoppingCondition={
        "MaxRuntimeInSeconds": 1800
    },

    Tags=[
        {"Key": "Project", "Value": "BasicMLOps"},
        {"Key": "Owner", "Value": "22110229"}
    ]
)

with open(".evaluation-job-name", "w") as f:
    f.write(job_name)

print("Evaluation Job:", job_name)
print("Job ARN:", response["ProcessingJobArn"])
print("Evaluation Output:", output)
