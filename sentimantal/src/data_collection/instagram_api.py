import os
import requests
from bs4 import BeautifulSoup
import random
from dotenv import load_dotenv

load_dotenv()

class InstagramCollector:
    def __init__(self, access_token=None):
        self.access_token = access_token or os.getenv("INSTAGRAM_ACCESS_TOKEN")

    def _scrape_web_viewer(self, username, max_results=5):
        """
        Attempts to scrape a public Instagram viewer as a secondary real-time method.
        (Note: These sites are unstable, but better than mock data)
        """
        viewers = [
            f"https://imginn.com/{username}/",
            f"https://dumpoir.com/v/{username}"
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

        for url in viewers:
            try:
                print(f"📡 Scraping Web Viewer: {url}")
                response = requests.get(url, headers=headers, timeout=15)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    # This logic depends on the specific site structure, often 'alt' tags in images
                    captions = []
                    if "imginn" in url:
                        items = soup.find_all('img')
                        captions = [i.get('alt') for i in items if i.get('alt') and len(i.get('alt')) > 5]
                    
                    if captions:
                        return captions[:max_results], True
            except:
                continue
        return [], False

    def get_comments(self, media_id, max_results=50):
        # Comments usually require official login/token due to dynamic loading
        if self.access_token and self.access_token.strip() != "":
            try:
                url = f"https://graph.facebook.com/v18.0/{media_id}/comments"
                params = {'fields': 'text,timestamp', 'access_token': self.access_token, 'limit': max_results}
                response = requests.get(url, params=params, timeout=10)
                data = response.json()
                if "data" in data:
                    return [item.get('text', '') for item in data['data']], True
            except:
                pass
        return [], False

    def get_captions(self, user_id="me", max_results=10):
        # 1. Try Official API first
        if self.access_token and self.access_token.strip() != "":
            try:
                url = f"https://graph.facebook.com/v18.0/me/media"
                params = {'fields': 'caption', 'access_token': self.access_token, 'limit': max_results}
                response = requests.get(url, params=params, timeout=10)
                data = response.json()
                if "data" in data:
                    return [item.get('caption', '') for item in data['data']], True
            except:
                pass
        
        # 2. Try Web Viewer Scraper as Fallback for public profiles
        # Note: 'user_id' for web scraper should be a username
        if not user_id or user_id == "me":
            # If no username, we can't scrape web
            return [], False
            
        return self._scrape_web_viewer(user_id, max_results)
