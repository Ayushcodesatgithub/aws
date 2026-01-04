import urllib.request

def lambda_handler(event, context):
    url = "https://api.github.com"
    with urllib.request.urlopen(url, timeout=10) as response:
        data = response.read().decode("utf-8")

    return {
        "statusCode": 200,
        "body": data[:200]
    }