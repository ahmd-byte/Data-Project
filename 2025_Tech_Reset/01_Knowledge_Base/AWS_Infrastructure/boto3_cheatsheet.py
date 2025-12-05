import boto3
from botocore.exceptions import ClientError

# --- 1. S3: Upload & List ---
def s3_operations(bucket_name):
    s3 = boto3.client('s3')
    
    # Upload
    try:
        s3.upload_file('local_file.txt', bucket_name, 'remote_file.txt')
        print("Upload successful")
    except ClientError as e:
        print(f"Error: {e}")

    # List
    response = s3.list_objects_v2(Bucket=bucket_name)
    if 'Contents' in response:
        for obj in response['Contents']:
            print(f"Found: {obj['Key']}")

# --- 2. EC2: Start/Stop Instances ---
def manage_ec2(instance_id):
    ec2 = boto3.client('ec2')
    
    # Start
    ec2.start_instances(InstanceIds=[instance_id])
    print(f"Starting {instance_id}...")
    
    # Wait for running state
    waiter = ec2.get_waiter('instance_running')
    waiter.wait(InstanceIds=[instance_id])
    print(f"{instance_id} is running!")

# --- 3. DynamoDB: Put Item ---
def add_to_dynamo(table_name, item_dict):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table(table_name)
    
    table.put_item(Item=item_dict)
    print("Item added")

if __name__ == "__main__":
    # Example usage (requires AWS credentials configured)
    # s3_operations('my-test-bucket-2025')
    pass
