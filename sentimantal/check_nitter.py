import requests
import random
import time

def check_nitter_health():
    instances = [
        "https://nitter.poast.org",
        "https://nitter.projectsegfau.lt",
        "https://nitter.unixfox.eu",
        "https://nitter.moomoo.me",
        "https://nitter.adminforge.de",
        "https://nitter.privacydev.net",
        "https://nitter.perennialteyssier.eu",
        "https://nitter.1d4.us",
        "https://nitter.kavin.rocks",
        "https://nitter.vstue.de",
        "https://nitter.net",
        "https://nitter.it",
        "https://nitter.cz"
    ]
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
    }
    
    working = []
    print("🚦 Checking Nitter instances...")
    for inst in instances:
        try:
            start = time.time()
            # Try a simple search for a popular term like "AI"
            url = f"{inst}/search?q=AI"
            resp = requests.get(url, headers=headers, timeout=10)
            latency = time.time() - start
            if resp.status_code == 200:
                if "tweet-content" in resp.text:
                    print(f"✅ {inst} (Latency: {latency:.2f}s)")
                    working.append(inst)
                else:
                    print(f"⚠️ {inst} - Page loaded but no tweets found (Rate Limit?)")
            else:
                print(f"❌ {inst} - Status {resp.status_code}")
        except Exception as e:
            print(f"❌ {inst} - Error: {e}")
            
    print("\n🏆 Working Instances:")
    for w in working:
        print(f"'{w}',")

if __name__ == "__main__":
    check_nitter_health()
