import os
from googleapiclient.discovery import build
import youtube_transcript_api
from youtube_transcript_api import YouTubeTranscriptApi
from dotenv import load_dotenv

load_dotenv()

class YouTubeCollector:
    def __init__(self, api_key=None):
        self.api_key = api_key
        if not self.api_key:
            try:
                env_path = os.path.join(os.getcwd(), '.env')
                if os.path.exists(env_path):
                    with open(env_path, 'r') as f:
                        for line in f:
                            if line.startswith('YOUTUBE_API_KEY='):
                                self.api_key = line.split('=')[1].strip()
                                break
            except Exception:
                pass

        if not self.api_key:
            self.api_key = os.getenv("YOUTUBE_API_KEY")
            
        if self.api_key and self.api_key.strip() != "" and "your_" not in self.api_key:
            self.youtube = build('youtube', 'v3', developerKey='AIzaSyACQ1fto7N85GlheEVaPw3ug9aDagrfQoo')
        else:
            self.youtube = None

    def _get_all_replies(self, parent_id):
        """Fetches ALL replies for a specific comment thread, even if there are hundreds."""
        replies = []
        try:
            next_page = None
            while True:
                results = self.youtube.comments().list(
                    part="snippet",
                    parentId=parent_id,
                    maxResults=100,
                    pageToken=next_page
                ).execute()
                
                for item in results.get("items", []):
                    replies.append(item["snippet"]["textDisplay"])
                
                next_page = results.get("nextPageToken")
                if not next_page:
                    break
            return replies
        except Exception:
            return []

    def get_comments(self, video_id, max_results=1500):
        """Exhaustively fetches all comment threads and ALL their replies."""
        if not self.youtube:
            return ["Sample 1", "Sample 2"]

        all_comments = []
        next_page_token = None
        
        try:
            while len(all_comments) < max_results:
                results = self.youtube.commentThreads().list(
                    part="snippet",
                    videoId=video_id,
                    textFormat="plainText",
                    maxResults=100,
                    pageToken=next_page_token
                ).execute()

                for item in results.get("items", []):
                    # 1. Top level comment
                    top_comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
                    all_comments.append(top_comment)
                    
                    # 2. Check total reply count
                    reply_count = item["snippet"]["totalReplyCount"]
                    if reply_count > 0:
                        # Fetch all replies for this specific thread
                        thread_replies = self._get_all_replies(item["id"])
                        all_comments.extend(thread_replies)
                    
                    if len(all_comments) >= max_results:
                        break
                
                next_page_token = results.get("nextPageToken")
                if not next_page_token:
                    break
                    
            print(f"✅ Deep Fetch Success: {len(all_comments)} comments synchronized.")
            return all_comments[:max_results]
        except Exception as e:
            print(f"Error in Deep Fetch: {e}")
            return all_comments
            
    def get_video_stats(self, video_id):
        if not self.youtube: return {"commentCount": "N/A", "title": "Mock Video Title"}
        try:
            results = self.youtube.videos().list(part="snippet,statistics", id=video_id).execute()
            if not results.get("items"):
                return {"commentCount": "0", "title": "Video Not Found"}
            
            stats = results["items"][0]["statistics"]
            stats["title"] = results["items"][0]["snippet"]["title"]
            return stats
        except Exception as e:
            print(f"Error fetching video stats: {e}")
            return {"commentCount": "0", "title": "Unknown Title"}

    def get_transcript(self, video_id):
        try:
            # Try to fetch English transcript specifically
            api = YouTubeTranscriptApi()
            transcript_list = api.list(video_id)
            try:
                # 1. Prefer manually created English
                transcript = transcript_list.find_manually_created_transcript(['en'])
            except:
                try:
                    # 2. Fallback to generated English
                    transcript = transcript_list.find_generated_transcript(['en'])
                except:
                    # 3. Fallback to any available English
                    transcript = transcript_list.find_transcript(['en'])
            
            transcript_data = transcript.fetch()
            full_text = " ".join([t.text for t in transcript_data])
            return full_text
        except Exception as e:
            print(f"Transcript Fetch Info: {e}")
            # Fallback: Return Description if Transcript fails
            try:
                stats = self.get_video_stats(video_id)
                # We need to fetch description specifically if not in stats
                video_response = self.youtube.videos().list(part="snippet", id=video_id).execute()
                description = video_response['items'][0]['snippet']['description']
                return f"[Transcript Unavailable. Using Description]: {description}"
            except:
                return "Transcript and Description unavailable."
