import os
import requests
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

def test_api():
    token = os.getenv("TWITTER_BEARER_TOKEN")
    if not token or "your_" in token:
        print("❌ No valid token in .env")
        return
    
    query = quote("#Technology")
    url = f"https://api.twitter.com/2/tweets/search/recent?query={query}"
    headers = {"Authorization": f"Bearer {token}"}
    
    print(f"📡 Testing Official Twitter API... (Token: {token[:10]}...)")
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("✅ API is WORKING!")
            print(f"Data: {response.json().get('meta', {}).get('result_count', 0)} tweets found.")
        else:
            print(f"❌ API Failed: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_api()
