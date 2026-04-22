# Lambda Log Ingestion Project

## Overview
A serverless AWS Lambda function that automatically generates structured 
log entries and ships them to Amazon CloudWatch Logs on a scheduled basis.

## Architecture
EventBridge (hourly trigger) → Lambda Function (Python) → CloudWatch Logs

## Technologies Used
- AWS Lambda (Python 3.14)
- Amazon CloudWatch Logs
- Amazon EventBridge (scheduled trigger)
- IAM (execution role)

## How It Works
1. EventBridge triggers the Lambda function every hour automatically
2. Lambda generates a structured log entry with timestamp and status
3. Log entry is automatically shipped to CloudWatch Log Group
4. CloudWatch stores and displays all execution logs

## Key Concepts Demonstrated
- Serverless computing with AWS Lambda
- Event-driven architecture
- Automated log ingestion and monitoring
- Scheduled function execution with EventBridge
- CloudWatch log management

## How to Deploy
1. Go to AWS Lambda → Create function → Author from scratch
2. Runtime: Python 3.14
3. Paste lambda_function.py code into the code editor
4. Click Deploy
5. Add trigger → EventBridge → rate(1 hour)
6. Test function and verify logs in CloudWatch Log Groups
