import boto3
from dotenv import load_dotenv

load_dotenv()

# ACCESS_KEY_ID = os.getenv('ACCESS_KEY_ID')
# SECRET_ACCESS_KEY = os.getenv('SECRET_ACCESS_KEY')

# Create an S3 client
s3 = boto3.resource('s3')

# Get the list of all buckets
for bucket in s3.buckets.all():
    print(bucket.name)
