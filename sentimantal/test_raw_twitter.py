import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TWITTER_BEARER_TOKEN")
url = "https://api.twitter.com/2/tweets/search/recent?query=python"
headers = {
    "Authorization": f"Bearer {token}"
}

print(f"Testing token: {token}")
response = requests.get(url, headers=headers)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.text}")
