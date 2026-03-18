from langchain_core.tools import tool
from typing import List
from models import YoutubeSearchResponse, YoutubeVideoData, YoutubeTranscriptResponse, YoutubeVideoTranscriptData, VideoDetails
from config import Config
import requests
from youtube_transcript_api import YouTubeTranscriptApi



config = Config()
YOUTUBE_API_KEY = config.YOUTUBE_API_KEY

def youtube_search(query: str) -> YoutubeSearchResponse:
    search_url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": 5,
        "key": YOUTUBE_API_KEY
    }

    response = requests.get(search_url, params=params).json()

    video_ids = [
        item["id"]["videoId"]
        for item in response.get("items", [])
    ]

    if not video_ids:
        return YoutubeSearchResponse(videos=[])

    stats_url = "https://www.googleapis.com/youtube/v3/videos"
    stats_params = {
        "part": "statistics,snippet",
        "id": ",".join(video_ids),
        "key": YOUTUBE_API_KEY
    }

    stats_response = requests.get(stats_url, params=stats_params).json()

    videos = []
    for item in stats_response.get("items", []):
        videos.append(
            YoutubeVideoData(
                video_title=item["snippet"]["title"],
                video_url=f"https://www.youtube.com/watch?v={item['id']}",
                view_count=int(item["statistics"].get("viewCount", 0))
            )
        )

    return YoutubeSearchResponse(videos=videos)


def fetch_video_transcript1(video_url: str) -> str:
    try:
        video_id = video_url.split("v=")[-1].split("&")[0]
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return " ".join(chunk["text"] for chunk in transcript)
    except Exception:
        return ""



def fetch_video_transcript(video_url: str) -> str:
    try:
        video_id = video_url.split("v=")[-1].split("&")[0]

        transcript = YouTubeTranscriptApi.get_transcript(
            video_id,
            languages=["en", "hi", "hi-IN"]
        )

        return " ".join(chunk["text"] for chunk in transcript)

    except Exception as e:
        return ""


# @tool
def fetch_youtube_review_transcripts(query: str) -> YoutubeTranscriptResponse:
    search_response = youtube_search(query)

    videos = []
    for video in search_response.videos:
        transcript_text = fetch_video_transcript(video.video_url)

        videos.append(
            YoutubeVideoTranscriptData(
                video_details=VideoDetails(
                    title=video.video_title,
                    url=video.video_url
                ),
                transcript=transcript_text
            )
        )

    return YoutubeTranscriptResponse(videos=videos)

if __name__ == "__main__":
    # query = "Dhurandhar Movie Review"
    # response = fetch_youtube_review_transcripts(query)

    # for video in response.videos:
    #     print(f"Title: {video.video_details.title}")
    #     print(f"URL: {video.video_details.url}")
    #     print(f"Transcript preview: {video.transcript[:300]}")
    #     print("-" * 40)

    t =  fetch_video_transcript('https://www.youtube.com/watch?v=v8tWh593qQ4')
    print(t)