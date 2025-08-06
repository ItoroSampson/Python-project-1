import boto3
from botocore.exceptions import ClientError

# --- Configuration ---
# Your S3 client is likely already configured for eu-north-1 from your AWS CLI
s3_client = boto3.client('s3')

# Replace with your actual bucket name
bucket_name = 'my-bucket-291182' # Make sure this is the correct bucket name!

# The key (name) of the object you want to delete in the S3 bucket
# This should be 'draft_content.json.bak' if that's what you uploaded.
object_key_to_delete = 'Standard_Mode_A_stylish_African_American_woman.mp4'

# --- Delete the Object ---
try:
    response = s3_client.delete_object(
        Bucket=bucket_name,
        Key=object_key_to_delete
    )
    print(f"Object '{object_key_to_delete}' deleted successfully from bucket '{bucket_name}'.")
    # You can print the response to see details, though for delete_object it's usually just metadata
    # print(response)

except ClientError as e:
    error_code = e.response['Error']['Code']
    error_message = e.response['Error']['Message']
    if error_code == 'NoSuchKey':
        print(f"Error: Object '{object_key_to_delete}' not found in bucket '{bucket_name}'.")
    elif error_code == 'AccessDenied':
        print(f"Error: Access Denied. Your user does not have 's3:DeleteObject' permission for '{bucket_name}/{object_key_to_delete}'.")
    else:
        print(f"An unexpected AWS error occurred: Code: {error_code}, Message: {error_message}")
        print(f"Full error response: {e.response}")
except Exception as e:
    print(f"An unexpected Python error occurred: {e}")

print("-" * 30)