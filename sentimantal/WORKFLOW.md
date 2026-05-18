# 🔄 Project Step-by-Step Workflow

This document explains the internal process of how the **HYBRID DEEP LEARNING MODEL FOR SENTIMENT ANALYSIS IN YOUTUBE VIDEO AND TWITTER COMMENTS** system works.

## Phase 1: Data Acquisition (Collecting)
1. **User Input**: Enter a YouTube URL or Twitter Keyword.
2. **Platform Routing**:
   - **YouTube**: Fetches transcript via `YouTubeTranscriptApi` and data via `Google API`.
   - **Twitter**: Uses API with automatic Nitter fallback for resilience.
3. **Preprocessing**: Cleans text, handles emojis, and expands slang for better AI context.

## Phase 2: Sentiment Processing (The Engine)
4. **AI Analysis**: Uses the **RoBERTa Transformer** model (Deep Learning).
5. **Hybrid Logic**:
   - Small texts are analyzed directly.
   - Long transcripts are chunked (400 words) and averaged.
6. **Heuristic Overrides (Ratio-Based Logic)**:
   - **Negative**: If >60% of keywords are negative, the result is forced to **Negative**.
   - **Positive**: If >80% of keywords are positive, the result is forced to **Positive**.

## Phase 3: Visualization (The Dashboard)
7. **Charts**: Generates Bar and Sunburst charts for sentiment distribution.
8. **Metrics**: Shows final "Transcript Sentiment" with confidence (%).
9. **Export**: Analyze and download data as CSV.

---
**Summary for User**: Link kudutha, AI check panni, density calculate panni, simplified results-ah dashboard-la report pannum.
