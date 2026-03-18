from pydantic import BaseModel, Field
from typing import List, TypedDict


class YoutubeVideoData(BaseModel):
    """Response model for YouTube search results."""
    video_title:str = Field(
        description="Title of the YouTube video "
    )
    video_url: str = Field(
        description="URL of the YouTube video"
     )
    view_count: int = Field(
        description="Number of views the video has"
    )
    
class YoutubeSearchResponse(BaseModel):
    """Response containing a list of YouTube video data."""
    videos: List[YoutubeVideoData] = Field(
        description="List of YouTube videos matching the search query"
    )




class VideoDetails(BaseModel):
    title: str = Field(
        description="Title of the YouTube review video"
    )
    url: str = Field(
        description="Direct URL of the YouTube review video"
    )


class YoutubeVideoTranscriptData(BaseModel):
    video_details: VideoDetails = Field(
        description="Metadata of the YouTube review video"
    )
    transcript: str = Field(
        description="Full transcript text of the video; empty string if unavailable"
    )


class YoutubeTranscriptResponse(BaseModel):
    videos: List[YoutubeVideoTranscriptData] = Field(
        description="List of YouTube review videos along with their transcripts"
    )


class VideoMovieReview(BaseModel):
    video_details: VideoDetails = Field(
        description="Metadata of the review video source"
    )

    overall_recommendation: str = Field(
        default="Not Available",
        description="Overall recommendation given in the review, such as Recommended, Not Recommended, or Mixed"
    )

    rating: str = Field(
        default="Not Available",
        description="Rating mentioned in the review (e.g. 7/10, 4 stars, or Not Available)"
    )

    story_plot: str = Field(
        default="Not Available",
        description="Summary of opinions on the movie’s story and plot in 2–3 lines"
    )

    direction: str = Field(
        default="Not Available",
        description="Assessment of the director’s execution and vision in 2–3 lines"
    )

    cinematography: str = Field(
        default="Not Available",
        description="Comments on visuals, camera work, lighting, and composition in 2–3 lines"
    )

    acting_performance: str = Field(
        default="Not Available",
        description="Evaluation of performances by lead and supporting actors in 2–3 lines"
    )

    music_background_score: str = Field(
        default="Not Available",
        description="Review of music, songs, and background score in 2–3 lines"
    )

    vfx_visual_effects: str = Field(
        default="Not Available",
        description="Opinion on visual effects quality and technical execution in 2–3 lines"
    )

    pacing_runtime: str = Field(
        default="Not Available",
        description="Comments on pacing, flow, and runtime balance in 2–3 lines"
    )



class FinalMovieReview(BaseModel):
    movie_name: str = Field(
        description="Name of the movie being reviewed"
    )

    overall_review: str = Field(
        default="Not Available",
        description="Overall consolidated summary of the movie review across all sources in 3–4 lines"
    )

    overall_recommendation: str = Field(
        default="Not Available",
        description="Final recommendation derived from all reviews: Recommended, Not Recommended, or Mixed"
    )

    average_rating: str = Field(
        default="Not Available",
        description="Aggregated rating derived from all available reviewer ratings (e.g. 7.8/10)"
    )

    story_plot: str = Field(
        default="Not Available",
        description="Consolidated summary of opinions on story and plot across all reviews in 2–3 lines"
    )

    direction: str = Field(
        default="Not Available",
        description="Consolidated assessment of the director’s execution and vision in 2–3 lines"
    )

    cinematography: str = Field(
        default="Not Available",
        description="Overall consensus on visuals, camera work, and shot composition in 2–3 lines"
    )

    acting_performance: str = Field(
        default="Not Available",
        description="Combined evaluation of lead and supporting cast performances in 2–3 lines"
    )

    music_background_score: str = Field(
        default="Not Available",
        description="Consensus on music, songs, and background score across reviews in 2–3 lines"
    )

    vfx_visual_effects: str = Field(
        default="Not Available",
        description="Overall opinion on visual effects and technical visuals in 2–3 lines"
    )

    pacing_runtime: str = Field(
        default="Not Available",
        description="Consolidated feedback on pacing, flow, and runtime balance in 2–3 lines"
    )

    final_verdict: str = Field(
        default="Not Available",
        description="Clear final verdict summarizing whether the movie is worth watching"
    )

