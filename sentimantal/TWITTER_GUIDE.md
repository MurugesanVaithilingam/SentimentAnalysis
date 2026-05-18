# 🐦 Twitter Analysis Guide

Namba project-la Twitter analysis epdi work aagudhu, adhai epdi use pannanum nu inga theliva irukku.

### ⚙️ Engine: How it works? (Official API vs Scraping)
Twitter-la irundhu data edukka namba **"Nitter Scraping"** method use panrom.
*   **Why?**: Twitter Official API romba costly (Paid).
*   **Our Solution**: Namba "Nitter" (Public Twitter Viewer) servers vazhiya, free-ah tweets-ah fetch panrom.
*   **Implication**: Idhuku **Login or API Key thevai illa!** Direct-ah work aagum.

---

### 🚀 How to Run Twitter Analysis?

#### Option 1: Track Trends (Hashtags)
Idhu "General Public Opinion" therinjika use aagum. Example: `#Leo`, `#CSK`, or `#AI`.

1.  Sidebar-la **"Twitter Analysis"** click pannunga.
2.  "Choose Analysis Type" la **"Track Trends (Search)"** select pannunga.
3.  **Search Keyword**: Edhavadhu oru topic podunga (e.g., `#Vijay`, `#Cricket`).
4.  **"Fetch & Analyze Tweets"** click pannunga.
5.  System "Scanning..." nu varum. Dheeran namba code **10-12 vera vera servers** (nitter.net, nitter.cz, etc.) try panni data eduka paakkum.
6.  **Success**: Tweets vandhadhum, Sentiment Graph & Positive/Negative tweets display aagum.

#### Option 2: Analyze Tweet Replies
Oru specific tweet-ku makkal enna solranga nu paaka.

1.  "Choose Analysis Type" la **"Analyze Specific Tweet (Replies)"** select pannunga.
2.  **Enter Tweet URL**: Twitter poyi oru tweet link copy panni paste pannunga.
    *   *Example*: `https://twitter.com/elonmusk/status/123456789`
3.  **Analyze** click pannunga.
4.  Andha tweet-ku vandha replies-ah eduthu sentiment paakkum.

---

### ⚠️ Important Note (Reliability)
Namba use panradhu **Public Free Servers** enbadhaal, sila samayam:
*   *"Twitter servers are busy"* or *"Rate Limited"* nu error vara vaaipu irukku.
*   **Solution**: Apdi vandha, **konjam neram kazhichu** (1-2 mins) thirumba try pannunga, alladhu vera Keyword try pannunga.

**Summary**: Twitter Analysis-ku neenga **special configuration edhum panna thevai illa**. Just project run pannitu, search pannuna podhum! 🎉
