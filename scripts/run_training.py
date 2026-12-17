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

with open(".processing-job-name") as f:
    processing_job = f.read().strip()

processing = sm.describe_processing_job(
    ProcessingJobName=processing_job
)

if processing["ProcessingJobStatus"] != "Completed":
    raise ValueError("Processing Job is not completed")

job_name = "basic-mlops-train-" + datetime.now(
    timezone.utc
).strftime("%Y%m%d-%H%M%S")

base = f"s3://{BUCKET}"

data_path = (
    f"{base}/processed-data/{processing_job}"
)

def channel(name):
    return {
        "ChannelName": name,
        "ContentType": "text/csv",
        "DataSource": {
            "S3DataSource": {
                "S3DataType": "S3Prefix",
                "S3Uri": f"{data_path}/{name}/",
                "S3DataDistributionType": "FullyReplicated"
            }
        }
    }

response = sm.create_training_job(
    TrainingJobName=job_name,

    RoleArn=ROLE,

    AlgorithmSpecification={
        "TrainingImage": IMAGE,
        "TrainingInputMode": "File"
    },

    HyperParameters={
        "objective": "reg:squarederror",
        "eval_metric": "rmse",
        "num_round": "60",
        "max_depth": "2",
        "eta": "0.15",
        "subsample": "0.8",
        "colsample_bytree": "0.8",
        "min_child_weight": "10",
        "early_stopping_rounds": "10",
        "seed": "42"
    },

    InputDataConfig=[
        channel("train"),
        channel("validation")
    ],

    OutputDataConfig={
        "S3OutputPath": f"{base}/model-artifacts/"
    },

    ResourceConfig={
        "InstanceType": "ml.m5.large",
        "InstanceCount": 1,
        "VolumeSizeInGB": 10
    },

    StoppingCondition={
        "MaxRuntimeInSeconds": 1800
    },

    Tags=[
        {"Key": "Project", "Value": "BasicMLOps"},
        {"Key": "Owner", "Value": "22110229"}
    ]
)

with open(".training-job-name", "w") as f:
    f.write(job_name)

print("Training Job Name:", job_name)
print("Training Job ARN:", response["TrainingJobArn"])
print("Model output:", f"{base}/model-artifacts/")
