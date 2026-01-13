from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import JSONFormatter
import json

# def get_transcript(video_id: str) -> list:
#     """
#     Fetches the transcript for a given YouTube video ID.

#     Args:
#         video_id (str): The YouTube video ID.

#     Returns:
#         list: A list of dictionaries containing the transcript data.
#     """
#     try:
#         transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
#         return transcript_list
#     except Exception as e:
#         print(f"Error fetching transcript: {e}")
#         return []

def main():
    video_id = "XpIMuCeEtSk"  # Replace with the actual video ID
    transcript = YouTubeTranscriptApi().fetch(video_id)
    if not transcript:
        print("No transcript found.")
        return
    formatter = JSONFormatter()
    json_formatted_list = formatter.format_transcript(transcript, indent=2)
    json_formatted_list = json.loads(json_formatted_list)
    json_formatted_list = [json["text"] for json in json_formatted_list]
    text = "".join(json_formatted_list)
    
    with open("transcript.json", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
