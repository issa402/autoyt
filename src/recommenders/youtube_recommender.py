"""
YouTube Recommender Module

Recommends YouTube videos based on detected topics using YouTube Data API v3.
Includes relevance scoring and filtering.
"""

from typing import List, Dict, Tuple, Optional
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import re


class YouTubeRecommender:
    """Recommend YouTube videos based on detected topics."""
    
    def __init__(self, api_key: str):
        """
        Initialize the YouTubeRecommender.
        
        Args:
            api_key: YouTube Data API v3 key
        
        Raises:
            ValueError: If API key is empty
        """
        if not api_key:
            raise ValueError(
                "YouTube API key is required.\n"
                "Get one from: https://console.cloud.google.com/apis/credentials"
            )
        
        try:
            self.youtube = build('youtube', 'v3', developerKey=api_key)
            print("✓ YouTube API client initialized successfully!")
        except Exception as e:
            raise Exception(f"Failed to initialize YouTube API client: {e}")
    
    def search_videos(
        self,
        keywords: List[Tuple[str, float]],
        max_results: int = 10,
        video_duration: str = 'medium',
        order: str = 'relevance'
    ) -> List[Dict]:
        """
        Search for videos related to keywords.
        
        Args:
            keywords: List of (keyword, score) tuples
            max_results: Maximum number of results to return
            video_duration: 'short' (<4min), 'medium' (4-20min), 'long' (>20min), 'any'
            order: 'relevance', 'date', 'rating', 'viewCount'
        
        Returns:
            List of video dictionaries from YouTube API
        """
        if not keywords:
            print("Warning: No keywords provided for search")
            return []
        
        # Build search query from top keywords
        query_parts = [kw[0] for kw in keywords[:3]]
        query = ' '.join(query_parts)
        
        print(f"Searching YouTube for: '{query}'")
        
        try:
            request = self.youtube.search().list(
                part='snippet',
                q=query,
                type='video',
                maxResults=max_results,
                relevanceLanguage='en',
                order=order,
                videoDuration=video_duration,
                videoEmbeddable='true',
                videoSyndicated='true'
            )
            
            response = request.execute()
            return response.get('items', [])
        
        except HttpError as e:
            if e.resp.status == 403:
                print("Error: YouTube API quota exceeded or invalid API key")
                print("Check your API key and quota at: https://console.cloud.google.com/apis/api/youtube.googleapis.com/quotas")
            else:
                print(f"YouTube API error: {e}")
            return []
        
        except Exception as e:
            print(f"Error searching videos: {e}")
            return []
    
    def get_video_details(self, video_ids: List[str]) -> Dict[str, Dict]:
        """
        Get detailed statistics for videos.
        
        Args:
            video_ids: List of video IDs
        
        Returns:
            Dictionary mapping video_id to video details
        """
        if not video_ids:
            return {}
        
        try:
            request = self.youtube.videos().list(
                part='statistics,contentDetails',
                id=','.join(video_ids[:50])  # API limit: 50 IDs per request
            )
            
            response = request.execute()
            
            # Create mapping of video_id to details
            details_map = {}
            for item in response.get('items', []):
                details_map[item['id']] = item
            
            return details_map
        
        except Exception as e:
            print(f"Error getting video details: {e}")
            return {}
    
    def calculate_relevance_score(
        self,
        video: Dict,
        keywords: List[Tuple[str, float]],
        video_details: Optional[Dict] = None
    ) -> float:
        """
        Calculate relevance score for a video.
        
        Scoring factors:
        - Title relevance (0-40 points)
        - Description relevance (0-20 points)
        - View count (0-20 points)
        - Like ratio (0-20 points)
        
        Args:
            video: Video dictionary from search results
            keywords: List of (keyword, score) tuples
            video_details: Optional detailed statistics
        
        Returns:
            Relevance score (0-100)
        """
        score = 0.0
        
        # Title relevance (0-40 points)
        title = video['snippet']['title'].lower()
        for keyword, weight in keywords:
            if keyword.lower() in title:
                score += weight * 40
        
        # Description relevance (0-20 points)
        description = video['snippet']['description'].lower()
        for keyword, weight in keywords:
            if keyword.lower() in description:
                score += weight * 20
        
        # Video statistics (0-40 points)
        if video_details:
            video_id = video['id'].get('videoId') or video['id']
            
            if video_id in video_details:
                stats = video_details[video_id].get('statistics', {})
                
                # View count (0-20 points)
                view_count = int(stats.get('viewCount', 0))
                if view_count > 0:
                    # Logarithmic scale: 1k views = 5pts, 10k = 10pts, 100k = 15pts, 1M+ = 20pts
                    import math
                    view_score = min(20, math.log10(view_count) * 5)
                    score += view_score
                
                # Like ratio (0-20 points)
                like_count = int(stats.get('likeCount', 0))
                if view_count > 0 and like_count > 0:
                    like_ratio = like_count / view_count
                    # Typical good ratio is 3-5%, scale accordingly
                    like_score = min(20, like_ratio * 400)
                    score += like_score
        
        return min(100, score)  # Cap at 100
    
    def recommend(
        self,
        keywords: List[Tuple[str, float]],
        max_recommendations: int = 5,
        min_score: float = 0.0
    ) -> List[Dict]:
        """
        Get recommended videos with relevance scores.
        
        Args:
            keywords: List of (keyword, score) tuples from topic detection
            max_recommendations: Maximum number of videos to recommend
            min_score: Minimum relevance score to include (0-100)
        
        Returns:
            List of recommendation dictionaries with:
                - 'video_id': YouTube video ID
                - 'title': Video title
                - 'channel': Channel name
                - 'description': Video description (truncated)
                - 'thumbnail': Thumbnail URL
                - 'url': Full YouTube URL
                - 'published_at': Publication date
                - 'relevance_score': Calculated relevance score
        """
        if not keywords:
            print("Warning: No keywords provided for recommendations")
            return []
        
        # Search for videos (get more than needed for filtering)
        videos = self.search_videos(keywords, max_results=max_recommendations * 2)
        
        if not videos:
            return []
        
        # Get detailed statistics
        video_ids = [v['id']['videoId'] for v in videos]
        video_details = self.get_video_details(video_ids)
        
        # Calculate relevance scores
        scored_videos = []
        for video in videos:
            score = self.calculate_relevance_score(
                video,
                keywords,
                video_details
            )
            
            # Skip videos below minimum score
            if score < min_score:
                continue
            
            video_id = video['id']['videoId']
            snippet = video['snippet']
            
            recommendation = {
                'video_id': video_id,
                'title': snippet['title'],
                'channel': snippet['channelTitle'],
                'description': snippet['description'][:200] + '...' if len(snippet['description']) > 200 else snippet['description'],
                'thumbnail': snippet['thumbnails']['medium']['url'],
                'url': f"https://www.youtube.com/watch?v={video_id}",
                'published_at': snippet['publishedAt'],
                'relevance_score': round(score, 2)
            }
            
            scored_videos.append(recommendation)
        
        # Sort by relevance score (descending)
        scored_videos.sort(key=lambda x: x['relevance_score'], reverse=True)
        
        # Return top N recommendations
        return scored_videos[:max_recommendations]


if __name__ == "__main__":
    # Test the recommender
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    print("Testing YouTubeRecommender...")
    print("=" * 60)
    
    api_key = os.getenv('YOUTUBE_API_KEY')
    
    if not api_key:
        print("❌ Error: YOUTUBE_API_KEY not found in environment")
        print("Please set it in your .env file")
        exit(1)
    
    print("\n1. Initializing YouTubeRecommender...")
    recommender = YouTubeRecommender(api_key=api_key)
    
    print("\n2. Testing Video Search:")
    test_keywords = [
        ('async programming', 0.9),
        ('python', 0.8),
        ('tutorial', 0.7)
    ]
    
    recommendations = recommender.recommend(
        test_keywords,
        max_recommendations=5
    )
    
    print(f"\n3. Found {len(recommendations)} recommendations:")
    for i, rec in enumerate(recommendations, 1):
        print(f"\n{i}. [{rec['relevance_score']:.1f}%] {rec['title']}")
        print(f"   Channel: {rec['channel']}")
        print(f"   URL: {rec['url']}")
    
    print("\n" + "=" * 60)
    print("YouTubeRecommender test complete!")

