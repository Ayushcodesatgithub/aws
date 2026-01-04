import json
import boto3

# Create SQS client
sqs = boto3.client('sqs')

# 🔴 Replace this with YOUR SQS Queue URL
QUEUE_URL = "PASTE_YOUR_SQS_QUEUE_URL_HERE"


def lambda_handler(event, context):
    """
    event  -> data coming from API Gateway
    context -> lambda runtime info (not used now)
    """

    print("Received event:", event)

    # Get HTTP method (GET / POST)
    method = event.get("httpMethod")

    # ---------- POST: Send message to SQS ----------
    if method == "POST":
        # Convert JSON string to Python dict
        body = json.loads(event["body"])

        name = body.get("name")
        email = body.get("email")

        if not name or not email:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "name and email are required"})
            }

        # Send message to SQS
        sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=json.dumps({
                "name": name,
                "email": email
            })
        )

        return {
            "statusCode": 201,
            "body": json.dumps({"message": "Message sent to SQS"})
        }

    # ---------- GET: Simple test ----------
    if method == "GET":
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Lambda is working"})
        }

    # ---------- Unsupported method ----------
    return {
        "statusCode": 405,
        "body": json.dumps({"error": "Method not allowed"})
    }
