import os
import tweepy
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("TWITTER_BEARER_TOKEN")
print(f"Token length: {len(token) if token else 0}")
if token:
    print(f"Token starts with: {token[:10]}...")
    print(f"Token ends with: ...{token[-10:]}")

client = tweepy.Client(bearer_token=token)

try:
    print("Testing connection to Twitter API...")
    # Just try to get our own app info or a simple search
    response = client.search_recent_tweets(query="test", max_results=10)
    print("✅ Success! API is working.")
    print(f"Found {len(response.data) if response.data else 0} tweets.")
except tweepy.TweepyException as e:
    print(f"❌ Failed! Error: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Status Code: {e.response.status_code}")
        print(f"Response Text: {e.response.text}")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
