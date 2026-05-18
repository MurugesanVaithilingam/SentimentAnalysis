from youtube_transcript_api import YouTubeTranscriptApi

def check_transcripts(video_id):
    try:
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        print(f"Transcript options for {video_id}:")
        for transcript in transcript_list:
            print(f" - Language: {transcript.language}, Code: {transcript.language_code}, Is Generated: {transcript.is_generated}")
    except Exception as e:
        print(f"Error listing transcripts: {e}")

if __name__ == "__main__":
    video_id = "OQXanWrIUF8"
    check_transcripts(video_id)
