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



# AWS Parameter Store

ssm = boto3.client('ssm', region_name='ap-south-1')

parameter_name = 'Dipanshu'

response = ssm.get_parameter(Name=parameter_name, WithDecryption=True)
parameter_value = response['Parameter']['Value']
print(parameter_value)
