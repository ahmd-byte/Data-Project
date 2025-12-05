import boto3
import time
import sys

# Effortless AWS App Deployment: EC2 Launcher
# Usage: python ec2_launcher.py <key_pair_name>

def launch_web_server(key_name, security_group_name='web-server-sg'):
    ec2 = boto3.resource('ec2')
    client = boto3.client('ec2')

    print(f"1. Creating Security Group: {security_group_name}...")
    try:
        sg = ec2.create_security_group(
            GroupName=security_group_name,
            Description='Allow HTTP and SSH'
        )
        sg.authorize_ingress(IpProtocol='tcp', FromPort=80, ToPort=80, CidrIp='0.0.0.0/0')
        sg.authorize_ingress(IpProtocol='tcp', FromPort=22, ToPort=22, CidrIp='0.0.0.0/0')
        sg_id = sg.id
    except client.exceptions.ClientError as e:
        if 'InvalidGroup.Duplicate' in str(e):
            print("   Security Group already exists. Using existing one.")
            response = client.describe_security_groups(GroupNames=[security_group_name])
            sg_id = response['SecurityGroups'][0]['GroupId']
        else:
            raise e

    print("2. Launching EC2 Instance (Amazon Linux 2023)...")
    # Using a standard Amazon Linux 2023 AMI (us-east-1). Change if in another region.
    # Note: This is a hardcoded AMI ID for demonstration. In production, look it up dynamically.
    ami_id = 'ami-0c7217cdde317cfec' # Example for us-east-1
    
    user_data_script = """#!/bin/bash
    yum update -y
    yum install -y httpd python3
    systemctl start httpd
    systemctl enable httpd
    echo "<h1>Deployed via Antigravity Protocol</h1><p>Timestamp: $(date)</p>" > /var/www/html/index.html
    """

    instances = ec2.create_instances(
        ImageId=ami_id,
        MinCount=1,
        MaxCount=1,
        InstanceType='t2.micro',
        KeyName=key_name,
        SecurityGroupIds=[sg_id],
        UserData=user_data_script,
        TagSpecifications=[{'ResourceType': 'instance', 'Tags': [{'Key': 'Name', 'Value': 'Antigravity-Web-Server'}]}]
    )
    
    instance = instances[0]
    print(f"   Instance {instance.id} launched. Waiting for running state...")
    instance.wait_until_running()
    instance.reload()
    
    print(f"3. Deployment Complete!")
    print(f"   Public IP: {instance.public_ip_address}")
    print(f"   URL: http://{instance.public_ip_address}")
    print("   (Give it a minute for the web server to start)")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python ec2_launcher.py <key_pair_name>")
        print("Note: Ensure you have your AWS credentials configured (~/.aws/credentials)")
    else:
        launch_web_server(sys.argv[1])
