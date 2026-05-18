from src.data_collection.twitter_api import TwitterCollector

collector = TwitterCollector()
result = collector.get_tweets("test")
print(f"Type of result: {type(result)}")
print(f"Length of result: {len(result)}")
print(f"Result: {result}")
