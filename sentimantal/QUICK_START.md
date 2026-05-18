# Quick Start Guide - API Configuration

This guide helps you set up the necessary API keys to unlock the full potential of the **HYBRID DEEP LEARNING MODEL FOR SENTIMENT ANALYSIS IN YOUTUBE VIDEO AND TWITTER COMMENTS** dashboard.

## 1. YouTube Data API (Google Cloud)
Required for analyzing live YouTube comments and video stats.

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project (e.g., "SentimentAnalyzer").
3. Navigate to **APIs & Services > Library**.
4. Search for "**YouTube Data API v3**" and enable it.
5. Go to **APIs & Services > Credentials**.
6. Click **Create Credentials > API Key**.
7. Copy the generated key.

## 2. Twitter (X) API v2
Required for searching recent tweets.

1. Go to the [Twitter Developer Portal](https://developer.twitter.com/en/portal/dashboard).
2. Sign up for a **Free** or **Basic** access account.
3. Create a new **Project** and **App**.
4. Navigate to the **Keys and Tokens** tab of your App.
5. Generate a **Bearer Token**.
6. Copy the token.

## 3. Instagram Graph API
Required for analyzing Instagram posts and captions.

1. You need a **Facebook Page** connected to a **Business Instagram Request**.
2. Go to [Meta for Developers](https://developers.facebook.com/).
3. Create an app (Type: **Business**).
4. Add the **Instagram Graph API** product.
5. Use the **Graph API Explorer** to generate a long-lived **User Access Token** with `instagram_basic` and `pages_show_list` permissions.

---

## 4. Setting Up the Environment

1. Locate the `.env` file in the project root directory.
2. Open it with a code editor or text editor.
3. Paste your keys into the corresponding fields:

```env
YOUTUBE_API_KEY=AIzaSy...
TWITTER_BEARER_TOKEN=AAAAAAAAAAAAAAAAAAAA...
INSTAGRAM_ACCESS_TOKEN=EAAB...
```

4. Save the file.
5. Restart the application for changes to take effect:
```bash
python run.py
```
