import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("UserData")

def lambda_handler(event, context):

    method = event["httpMethod"]

    # -------------------------
    # PUT → STORE DATA
    # -------------------------
    if method == "PUT":
        body = json.loads(event["body"])
        name = body.get("name")

        if not name:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Name is required"})
            }

        table.put_item(
            Item={
                "name": name
            }
        )

        return {
            "statusCode": 201,
            "body": json.dumps({"message": "Name stored", "name": name})
        }

    # -------------------------
    # GET → FETCH DATA
    # -------------------------
    if method == "GET":
        params = event.get("queryStringParameters")

        if not params or "name" not in params:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Name query parameter required"})
            }

        name = params["name"]

        response = table.get_item(
            Key={
                "name": name
            }
        )

        if "Item" not in response:
            return {
                "statusCode": 404,
                "body": json.dumps({"error": "Name not found"})
            }

        return {
            "statusCode": 200,
            "body": json.dumps(response["Item"])
        }

    # -------------------------
    # OTHER METHODS
    # -------------------------
    return {
        "statusCode": 405,
        "body": json.dumps({"error": "Method not allowed"})
    }

