import boto3
from botocore.exceptions import ClientError


s3_client = boto3.client('s3') 




bucket_name = 'my-bucket-1234' 


desired_bucket_region = 'eu-north-1'

try:
    response = s3_client.create_bucket(
        ACL='private', 
        Bucket=bucket_name,
        CreateBucketConfiguration={
           e.
            'LocationConstraint': desired_bucket_region
        }
    )
    print(f"Bucket '{bucket_name}' created successfully in region '{desired_bucket_region}'.")
    print(response)

except ClientError as e:
    error_code = e.response['Error']['Code']
    error_message = e.response['Error']['Message']

    if error_code == 'BucketAlreadyOwnedByYou':
        print(f"Error: Bucket '{bucket_name}' already exists and is owned by your AWS account.")
    elif error_code == 'BucketAlreadyExists':
        print(f"Error: Bucket '{bucket_name}' already exists globally and is NOT owned by your AWS account. Please choose a different, globally unique bucket name.")
    elif error_code == 'IllegalLocationConstraintException':
        print(f"Error: IllegalLocationConstraintException (Code: {error_code}).")
        print(f"Message: {error_message}")
        print(f"Troubleshooting: This usually means the 'LocationConstraint' in your CreateBucketConfiguration")
        print(f"                 ({desired_bucket_region}) does not match the region your client is targeting,")
        print(f"                 or it was missing entirely for a non-us-east-1 region.")
        print(f"                 Verify your AWS CLI configuration and the 'Location # This is CRUCIAL for any region other than us-east-1.
            # It must match the region where the create_bucket request is being madConstraint' in your code.")
    else:
        print(f"An unexpected AWS error occurred: Code: {error_code}, Message: {error_message}")
        print(f"Full error response: {e.response}")
except Exception as e:
    print(f"An unexpected Python error occurred: {e}")
