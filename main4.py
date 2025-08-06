import boto3
from botocore.exceptions import ClientError

# --- Configuration ---
s3_client = boto3.client('s3')

# Replace with your actual bucket name
bucket_name = 'my-bucket-291182' # Ensure this is the correct bucket name!

# The region of the bucket you are trying to delete (must match where the bucket exists)
bucket_region = 'eu-north-1' # Match the region where you created the bucket

# --- Delete the Bucket ---
try:
    # It's good practice to explicitly specify the region when deleting a bucket
    # though boto3 client generally handles it if configured correctly.
    s3_client.delete_bucket(
        Bucket=bucket_name,
        # For non-us-east-1 buckets, the client making the request must be configured
        # for that region. If you specified region_name='eu-north-1' when creating
        # the client, this is handled.
        # ExpectedBucketOwner='your_account_id_here' # Optional, but can add a layer of safety if you know your account ID
    )
    print(f"Bucket '{bucket_name}' deleted successfully from region '{bucket_region}'.")

except ClientError as e:
    error_code = e.response['Error']['Code']
    error_message = e.response['Error']['Message']

    if error_code == 'BucketNotEmpty':
        print(f"Error: Bucket '{bucket_name}' is not empty. You must delete all objects from the bucket before you can delete the bucket itself.")
    elif error_code == 'NoSuchBucket':
        print(f"Error: Bucket '{bucket_name}' does not exist in region '{bucket_region}'.")
    elif error_code == 'AccessDenied':
        print(f"Error: Access Denied. Your user does not have 's3:DeleteBucket' permission for '{bucket_name}'.")
    else:
        print(f"An unexpected AWS error occurred: Code: {error_code}, Message: {error_message}")
        print(f"Full error response: {e.response}")
except Exception as e:
    print(f"An unexpected Python error occurred: {e}")