import boto3
from datetime import datetime, timezone

REGION = "us-east-1"
BUCKET = "basic-mlops-339712951007"
ROLE = "arn:aws:iam::339712951007:role/LabRole"

IMAGE = (
    "683313688378.dkr.ecr.us-east-1.amazonaws.com"
    "/sagemaker-scikit-learn:1.2-1-cpu-py3"
)

sm = boto3.client("sagemaker", region_name=REGION)

job_name = "basic-mlops-process-" + datetime.now(
    timezone.utc
).strftime("%Y%m%d-%H%M%S")

base = f"s3://{BUCKET}"
output = f"{base}/processed-data/{job_name}"

owner = input("Nhap gia tri tag Owner nhu tuan 1: ").strip()

if not owner:
    raise ValueError("Owner tag is required")

def processing_input(name, key, local_path):
    return {
        "InputName": name,
        "S3Input": {
            "S3Uri": f"{base}/{key}",
            "LocalPath": local_path,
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
            "/opt/ml/processing/input/code/preprocess.py"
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
            "scripts/preprocess.py",
            "/opt/ml/processing/input/code"
        ),
        processing_input(
            "raw",
            "raw-data/data_v1.csv",
            "/opt/ml/processing/input/raw"
        ),
        processing_input(
            "test-input",
            "evaluation/test.csv",
            "/opt/ml/processing/input/test"
        )
    ],

    ProcessingOutputConfig={
        "Outputs": [
            {
                "OutputName": name,
                "S3Output": {
                    "S3Uri": f"{output}/{name}/",
                    "LocalPath": f"/opt/ml/processing/output/{name}",
                    "S3UploadMode": "EndOfJob"
                }
            }
            for name in ["train", "validation", "test", "encoder"]
        ]
    },

    StoppingCondition={
        "MaxRuntimeInSeconds": 1800
    },

    Tags=[
        {"Key": "Project", "Value": "BasicMLOps"},
        {"Key": "Owner", "Value": owner}
    ]
)

with open(".processing-job-name", "w") as f:
    f.write(job_name)

print("Job Name:", job_name)
print("Job ARN:", response["ProcessingJobArn"])
print("Output:", output)
