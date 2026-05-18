from src.data_collection.twitter_api import TwitterCollector

def test_syndication():
    collector = TwitterCollector()
    # Test with a popular public tweet ID (e.g., Elon Musk's tweet or similar)
    # Using a known ID: 1754221190000000000 (example)
    # Let's try to get a real one
    test_id = "1751336423942000000" # This is a random ID, let's try a real one like a known tech tweet
    
    # Try Elon Musk's tweet about SpaceX or something stable
    # https://twitter.com/SpaceX/status/1757823528859152433
    test_id = "1757823528859152433"
    
    print(f"📡 Testing Syndication API for Tweet ID: {test_id}")
    results, source = collector._fetch_from_syndication(test_id)
    
    if results:
        print(f"✅ Success! Source: {source}")
        print(f"Text: {results[0][:100]}...")
    else:
        print("❌ Syndication API failed or tweet not found.")

if __name__ == "__main__":
    test_syndication()
