import os
from dotenv import load_dotenv, find_dotenv

print(f"Current Directory: {os.getcwd()}")
print(f"Looking for .env file: {find_dotenv()}")
load_dotenv(find_dotenv())

key = os.getenv("YOUTUBE_API_KEY")
if key:
    print(f"YOUTUBE_API_KEY found: {key[:10]}...{key[-4:]}")
else:
    print("YOUTUBE_API_KEY NOT FOUND in environment.")

# Check files in current dir
print("Files in current directory:", os.listdir())
