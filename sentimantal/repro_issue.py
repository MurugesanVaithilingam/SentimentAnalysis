import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from preprocessing.cleaner import TextCleaner
from sentiment_analysis.analyzer import SentimentAnalyzer
from data_collection.youtube_api import YouTubeCollector

def test_video_sentiment(video_id):
    collector = YouTubeCollector()
    analyzer = SentimentAnalyzer()
    cleaner = TextCleaner()
    
    transcript = collector.get_transcript(video_id)
    with open('transcript_debug.txt', 'w', encoding='utf-8') as f:
        f.write(transcript)
    
    cleaned_transcript = cleaner.clean(transcript)
    with open('cleaned_transcript_debug.txt', 'w', encoding='utf-8') as f:
        f.write(cleaned_transcript)
    print(f"\nCleaned Transcript saved to cleaned_transcript_debug.txt")
    
    result = analyzer.analyze_long_text(cleaned_transcript)
    
    print(f"\nAnalysis Result:")
    print(f"Label: {result['label']}")
    print(f"Score: {result['score']}")
    print(f"All Scores: {result['all_scores']}")
    print(f"Architecture: {result['architecture']}")

if __name__ == "__main__":
    video_id = "sURTQXxrynQ"
    test_video_sentiment(video_id)
