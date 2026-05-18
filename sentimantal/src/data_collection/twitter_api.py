import os
import tweepy

# ── ntscraper: No API key needed, no credits needed ──────────────────────────
try:
    from ntscraper import Nitter
    NTSCRAPER_AVAILABLE = True
except ImportError:
    NTSCRAPER_AVAILABLE = False


class TwitterCollector:
    def __init__(self):
        self.client = None
        self.error_message = ""
        self._connect_api()

    def _connect_api(self):
        """Tweepy client (fallback only — only used if ntscraper fails)."""
        bearer_token = r"AAAAAAAAAAAAAAAAAAAAAG4w7wEAAAAA5NL00EfmnDuWIU06o9hSA%2F7oD94%3DjvZzKQHG71BvJwNCl0MzlFwTFnG5NiPLT47jMe4LM8msFTTeWR"
        if not bearer_token:
            self.error_message = "TWITTER_BEARER_TOKEN not found in .env"
            return
        try:
            self.client = tweepy.Client(
                bearer_token=bearer_token,
                consumer_key= "KViMb8ZI5U9e7YWitY3Q6pXYO",
                consumer_secret="3F0JdvyCy0xKFKViwyPH6fGhHBZBqDnOLD2j1alZNhZD4zMkus",
                access_token="2025811917831647232-CsFpGbS0iwfRxzpbE52z5Gt6Skk9sk",
                access_token_secret="dpboPxH91NCuisID6Fsi3HiW0OsrilBRoPqNnr6Foq5yM",
                wait_on_rate_limit=True
            )
        except Exception as e:
            self.error_message = str(e)
            self.client = None

    # ── 1. SEARCH by keyword / hashtag (NO API KEY NEEDED) ──────────────────
    def get_tweets(self, query, max_results=20):
        if NTSCRAPER_AVAILABLE:
            try:
                scraper = Nitter(log_level=1, skip_instance_check=False)
                term = query.replace("#", "").strip()
                results = scraper.get_tweets(term, mode="hashtag", number=max_results)
                if results and results.get("tweets"):
                    tweets = [t.get("text", "") for t in results["tweets"] if t.get("text")]
                    if tweets:
                        return tweets, "Nitter Scraper (Free • No API Credits)"
            except Exception as e:
                self.error_message = f"Nitter scrape failed: {e}"

        if self.client:
            try:
                response = self.client.search_recent_tweets(
                    query=f"{query} -is:retweet lang:en",
                    max_results=max(10, min(max_results, 100)),
                    tweet_fields=["text"]
                )
                if response.data:
                    return [t.text for t in response.data], "Twitter API (Live)"
                self.error_message = "No tweets found."
            except Exception as e:
                self.error_message = str(e)

        return [], False

    # ── 2. REPLIES to a tweet URL (NO API KEY NEEDED) ───────────────────────
    def get_comments(self, tweet_url, max_results=20):
        if NTSCRAPER_AVAILABLE:
            try:
                scraper = Nitter(log_level=1, skip_instance_check=False)
                results = scraper.get_tweet_comments(tweet_url, number=max_results)
                if results and results.get("comments"):
                    replies = [c.get("text", "") for c in results["comments"] if c.get("text")]
                    if replies:
                        return replies, "Nitter Scraper (Free • No API Credits)"
            except Exception as e:
                self.error_message = f"Nitter comment fetch failed: {e}"

        if self.client:
            try:
                tweet_id = tweet_url.strip("/").split("/")[-1].split("?")[0]
                response = self.client.search_recent_tweets(
                    query=f"conversation_id:{tweet_id} -is:retweet",
                    max_results=max(10, min(max_results, 100)),
                    tweet_fields=["text"]
                )
                if response.data:
                    return [t.text for t in response.data], "Twitter API (Live)"
                self.error_message = "No replies found."
            except Exception as e:
                self.error_message = str(e)

        return [], False

    # ── 3. ACCOUNT username analysis (NO API KEY NEEDED) ────────────────────
    def get_tweets_by_user(self, username, max_results=20):
        username = username.replace("@", "").strip()

        if NTSCRAPER_AVAILABLE:
            try:
                scraper = Nitter(log_level=1, skip_instance_check=False)
                results = scraper.get_tweets(username, mode="user", number=max_results)
                if results and results.get("tweets"):
                    tweets = [t.get("text", "") for t in results["tweets"] if t.get("text")]
                    profile = results.get("profile", {})
                    user_info = {
                        "name": profile.get("name", username.title()),
                        "username": username,
                        "followers": self._parse_count(profile.get("followers", "0")),
                        "following": self._parse_count(profile.get("following", "0")),
                        "tweet_count": self._parse_count(profile.get("tweets", "0")),
                        "description": profile.get("bio", "")
                    }
                    if tweets:
                        return tweets, user_info, f"@{username} (Nitter • Free)", None
                self.error_message = f"No tweets found for @{username} via Nitter."
            except Exception as e:
                self.error_message = f"Nitter user fetch failed: {e}"

        if self.client:
            try:
                user_resp = self.client.get_user(
                    username=username,
                    user_fields=["name", "username", "description", "public_metrics"]
                )
                if not user_resp.data:
                    return [], None, False, f"User @{username} not found."
                user = user_resp.data
                user_info = {
                    "name": user.name,
                    "username": user.username,
                    "followers": user.public_metrics.get("followers_count", 0),
                    "following": user.public_metrics.get("following_count", 0),
                    "tweet_count": user.public_metrics.get("tweet_count", 0),
                    "description": user.description or ""
                }
                tweets_resp = self.client.get_users_tweets(
                    id=user.id,
                    max_results=max(5, min(max_results, 100)),
                    tweet_fields=["text"],
                    exclude=["retweets", "replies"]
                )
                if tweets_resp.data:
                    return [t.text for t in tweets_resp.data], user_info, f"@{username} (Live API)", None
            except tweepy.errors.Forbidden:
                return [], None, False, (
                    "403 Forbidden: Free API tier can only fetch your own account's tweets."
                )
            except Exception as e:
                return [], None, False, str(e)

        return [], None, False, self.error_message or "Both Nitter and Tweepy failed."

    def _parse_count(self, value):
        try:
            if isinstance(value, int):
                return value
            value = str(value).replace(",", "").strip()
            if value.endswith("K"):
                return int(float(value[:-1]) * 1_000)
            if value.endswith("M"):
                return int(float(value[:-1]) * 1_000_000)
            return int(value)
        except Exception:
            return 0

    # ── 4. DEMO fallback ─────────────────────────────────────────────────────
    def get_sample_data(self, query):
        sample_tweets = [
            f"Really excited about the latest updates on {query}! The future looks bright.",
            f"I'm so frustrated with {query} lately. Nothing seems to work properly.",
            f"Just read about {query}. Interesting developments, not sure how I feel yet.",
            f"The new {query} launch was absolutely brilliant! Exceeded all expectations.",
            f"{query} is becoming a complete disaster. Totally disappointed.",
            f"Neutral take on {query}: some good points, some bad. Mixed bag overall.",
            f"Loving every moment of {query}! Highly recommend to everyone.",
            f"Can someone explain why {query} is getting so much attention? Seems overhyped.",
            f"Had an amazing experience with {query} today. 10/10 would recommend!",
            f"{query} needs serious improvements before it can compete in this space.",
            f"The community around {query} is incredibly supportive and welcoming.",
            f"I've seen better. {query} isn't living up to the hype at all.",
            f"Genuinely impressed by {query}! Didn't expect it to be this good.",
            f"Major concerns about the direction {query} is heading. Not looking good.",
            f"Overall {query} is fine. Nothing groundbreaking but gets the job done."
        ]
        return sample_tweets, "Simulated Environment"

    def get_sample_user_data(self, username):
        username = username.replace("@", "").strip()
        sample_tweets = [
            "Excited to share our latest work! Big things coming soon. Stay tuned.",
            "Had a rough week. Not everything goes as planned, but we keep pushing.",
            "Thank you to all our amazing followers for the continued support!",
            "New update dropping this Friday. You won't be disappointed.",
            "Sometimes you just have to step back and breathe. Self-care is important.",
            "Absolutely loving the feedback from the community. You all are the best!",
            "Facing some challenges right now but staying positive and focused.",
            "Just hit a major milestone! Couldn't have done it without this community.",
            "Honest opinion: the industry needs more transparency and accountability.",
            "Grateful for every single one of you. This journey has been incredible."
        ]
        sample_user_info = {
            "name": username.title(),
            "username": username,
            "followers": 12500,
            "following": 340,
            "tweet_count": 4820,
            "description": f"Demo profile for @{username} (simulated data)"
        }
        return sample_tweets, sample_user_info, "Simulated Environment", None