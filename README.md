# AWS Learning Notes

This README collects the AWS topics I have learned so far. `Notes.txt` is the running record of topics covered; this page expands that list with the examples currently in the project.

## Topics covered

- **AWS overview** — introductory AWS concepts and services.
- **AWS Console** — working with AWS through the web console.
- **AWS CLI** — using the command line to interact with AWS.
- **AWS CloudShell** — using a browser-based shell in the AWS environment.
- **IAM** — AWS identity and access management.
- **Amazon S3** — object storage and buckets.
- **AWS SDK** — accessing AWS services from code with an SDK.
- **AWS Systems Manager Parameter Store** — storing and retrieving configuration values and secrets.
- **Amazon EC2** — virtual compute instances.

## Boto3 practice

The `boto3-course` folder contains a Python example using the AWS SDK for Python (Boto3):

- Creates an S3 resource and lists the names of all buckets available to the configured AWS identity.
- Creates an SSM client in the `ap-south-1` region and retrieves the parameter named `Dipanshu` with decryption enabled.

The example relies on Boto3's configured AWS credentials and region, with `python-dotenv` loaded in the script. Keep credentials out of source control; use an appropriate AWS credential provider or local environment configuration.

## Learning record

See [`Notes.txt`](Notes.txt) for the concise list of topics recorded so far. Add newly covered AWS topics there, then expand this README with explanations or examples as they are practiced.
