import boto3
s3_client = boto3.client('s3')

response = s3_client.upload_file(r'C:\Users\ITORO SAMSON\Downloads\Downloads\Standard_Mode_A_stylish_African_American_woman.mp4', 'my-bucket-291182', 'Standard_Mode_A_stylish_African_American_woman.mp4')