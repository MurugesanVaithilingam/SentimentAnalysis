# HYBRID DEEP LEARNING MODEL FOR SENTIMENT ANALYSIS IN YOUTUBE VIDEO AND TWITTER COMMENTS

A powerful, AI-driven sentiment analysis system that aggregates and analyzes content from **YouTube**, **Twitter (X)**, and **Instagram**. This project uses state-of-the-art transformer models (RoBERTa) to classify text into Positive, Negative, or Neutral sentiments.

## 🚀 Key Features
- **Multi-Platform Support**: Fetch and analyze data from YouTube (comments & transcripts), Twitter (tweets), and Instagram (captions).
- **Advanced NLP Pipeline**:
    - Emoji to text conversion.
    - Social media slang expansion.
    - Lemmatization and noise removal.
- **Sentiment Engine**:
    - **Short Text**: RoBERTa-based model trained on millions of tweets.
    - **Long Text**: Sequential/Chunked analysis for video transcripts or LSTM-based recurrent model.
- **GPU Acceleration**: Built-in support for CUDA to speed up transformer inference.
- **Premium Dashboard**: Real-time visualizations using Streamlit and Plotly.
- **Data Portability**: Export any analysis result directly to **CSV** for external use.
- **Live Evaluator**: Run benchmarks against provided datasets to verify model accuracy.

## 🛠 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository_url>
   cd sentimantal
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys (Optional)**:
   Create a `.env` file in the root directory (see `QUICK_START.md` for detailed instructions):
   ```env
   YOUTUBE_API_KEY=your_key_here
   TWITTER_BEARER_TOKEN=your_token_here
   INSTAGRAM_ACCESS_TOKEN=your_token_here
   ```
   *Note: The app runs in "Mock Mode" with sample data if keys are not provided.*

## 📈 Usage

Run the dashboard:
```bash
python run.py
```

## 🧠 Model Details
- **Base Model**: `cardiffnlp/twitter-roberta-base-sentiment-latest`
- **Recurrent Model**: LSTM-based binary classifier (Neg/Pos) for longer transcripts.
- **Labels**:
    - 😃 Positive
    - 😐 Neutral
    - 😡 Negative

## 📊 Dashboard Visuals
- Sentiment Distribution (Pie Charts)
- Response Frequency (Bar Charts)
- Content Vibe Check (Funnel Charts)
- Learning Progression (Trend Analysis)
- Live Accuracy Benchmark Table
- Interactive Data Tables with CSV Export

---
Developed for high-accuracy social media monitoring and brand reputation management.
