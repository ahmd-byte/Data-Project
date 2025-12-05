# AWS Core Infrastructure: Service Map

## 1. Compute: EC2 (Elastic Compute Cloud)
- **Concept**: Virtual servers in the cloud. You manage the OS.
- **Key Terms**:
    - **AMI**: Amazon Machine Image (OS template).
    - **Instance Type**: Hardware specs (e.g., `t3.micro` for general purpose, `c5` for compute).
    - **Security Group**: Virtual firewall (allow port 22 for SSH, 80 for HTTP).

## 2. Storage: S3 (Simple Storage Service)
- **Concept**: Object storage. Infinite bucket for files.
- **Key Terms**:
    - **Bucket**: The container (must have a globally unique name).
    - **Object**: The file itself.
    - **Key**: The path to the file (e.g., `images/logo.png`).

## 3. Security: IAM (Identity and Access Management)
- **Concept**: Who can do what.
- **Key Terms**:
    - **User**: A person or service.
    - **Role**: A hat that a user or service (like EC2) can wear to get permissions.
    - **Policy**: The rules written in JSON (Allow/Deny actions).

## 4. Serverless: Lambda
- **Concept**: Run code without provisioning servers. Pay per millisecond.
- **Trigger**: What starts the code (API Gateway, S3 upload, Cron).

## 5. Network: VPC (Virtual Private Cloud)
- **Concept**: Your isolated network slice in the cloud.
- **Subnets**: Public (has internet gateway) vs. Private (no direct internet).
