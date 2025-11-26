"""
Subtitle Extractor Module

Extracts subtitles/captions from YouTube videos with timestamps.
Supports multiple languages and auto-generated captions.
"""

import re
from typing import List, Dict, Optional
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)


class SubtitleExtractor:
    """Extract subtitles from YouTube videos."""
    
    def __init__(self):
        """Initialize the SubtitleExtractor."""
        pass
    
    @staticmethod
    def extract_video_id(url: str) -> str:
        """
        Extract video ID from various YouTube URL formats.
        
        Supports:
        - https://www.youtube.com/watch?v=VIDEO_ID
        - https://youtu.be/VIDEO_ID
        - https://www.youtube.com/embed/VIDEO_ID
        
        Args:
            url: YouTube video URL
            
        Returns:
            Video ID string
            
        Raises:
            ValueError: If URL format is invalid
        """
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
            r'youtube\.com\/embed\/([^&\n?#]+)',
            r'^([a-zA-Z0-9_-]{11})$',  # Direct video ID
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        raise ValueError(
            f"Invalid YouTube URL: {url}\n"
            "Supported formats:\n"
            "  - https://www.youtube.com/watch?v=VIDEO_ID\n"
            "  - https://youtu.be/VIDEO_ID\n"
            "  - VIDEO_ID (11 characters)"
        )
    
    def get_transcript(
        self,
        video_url: str,
        languages: Optional[List[str]] = None
    ) -> List[Dict]:
        """
        Get transcript with timestamps from a YouTube video.
        
        Args:
            video_url: YouTube video URL or video ID
            languages: List of preferred language codes (e.g., ['en', 'es'])
                      Defaults to ['en']
        
        Returns:
            List of dictionaries with keys:
                - 'start': Start time in seconds (float)
                - 'duration': Duration in seconds (float)
                - 'text': Subtitle text (str)
        
        Raises:
            ValueError: If video ID cannot be extracted
            Exception: If transcript cannot be retrieved
        """
        if languages is None:
            languages = ['en']
        
        try:
            # Extract video ID
            video_id = self.extract_video_id(video_url)
            
            # Try to get transcript in preferred languages
            try:
                transcript = YouTubeTranscriptApi.get_transcript(
                    video_id,
                    languages=languages
                )
                return transcript
            
            except NoTranscriptFound:
                # Try to get any available transcript
                print(f"⚠️  No transcript found in {languages}, trying other languages...")
                transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
                
                # Try manually created transcripts first
                try:
                    for transcript_info in transcript_list:
                        if not transcript_info.is_generated:
                            print(f"✓ Found manual transcript in {transcript_info.language}")
                            return transcript_info.fetch()
                except:
                    pass
                
                # Fall back to auto-generated transcripts
                try:
                    for transcript_info in transcript_list:
                        if transcript_info.is_generated:
                            print(f"✓ Found auto-generated transcript in {transcript_info.language}")
                            return transcript_info.fetch()
                except:
                    pass
                
                raise Exception(
                    f"No transcripts available for video {video_id}.\n"
                    "The video may not have captions enabled."
                )
        
        except TranscriptsDisabled:
            raise Exception(
                f"Transcripts are disabled for video {video_id}.\n"
                "The video owner has disabled captions."
            )
        
        except VideoUnavailable:
            raise Exception(
                f"Video {video_id} is unavailable.\n"
                "The video may be private, deleted, or region-restricted."
            )
        
        except Exception as e:
            if "Invalid YouTube URL" in str(e):
                raise
            raise Exception(f"Error fetching transcript: {str(e)}")
    
    def get_transcript_with_metadata(
        self,
        video_url: str,
        languages: Optional[List[str]] = None
    ) -> Dict:
        """
        Get transcript along with metadata.
        
        Args:
            video_url: YouTube video URL or video ID
            languages: List of preferred language codes
        
        Returns:
            Dictionary with:
                - 'video_id': Video ID
                - 'video_url': Full video URL
                - 'transcript': List of subtitle entries
                - 'total_entries': Number of subtitle entries
                - 'duration': Approximate video duration in seconds
        """
        video_id = self.extract_video_id(video_url)
        transcript = self.get_transcript(video_url, languages)
        
        # Calculate approximate duration
        if transcript:
            last_entry = transcript[-1]
            duration = last_entry['start'] + last_entry['duration']
        else:
            duration = 0
        
        return {
            'video_id': video_id,
            'video_url': f"https://www.youtube.com/watch?v={video_id}",
            'transcript': transcript,
            'total_entries': len(transcript),
            'duration': duration
        }


if __name__ == "__main__":
    # Test the extractor
    print("Testing SubtitleExtractor...")
    print("=" * 60)
    
    extractor = SubtitleExtractor()
    
    # Test video ID extraction
    test_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ",
        "dQw4w9WgXcQ"
    ]
    
    print("\n1. Testing Video ID Extraction:")
    for url in test_urls:
        try:
            video_id = extractor.extract_video_id(url)
            print(f"✓ {url[:50]:50s} → {video_id}")
        except Exception as e:
            print(f"✗ {url[:50]:50s} → Error: {e}")
    
    print("\n2. Testing Transcript Extraction:")
    print("Enter a YouTube URL to test (or press Enter to skip):")
    test_url = input("> ").strip()
    
    if test_url:
        try:
            result = extractor.get_transcript_with_metadata(test_url)
            print(f"\n✓ Successfully extracted transcript!")
            print(f"  Video ID: {result['video_id']}")
            print(f"  Total Entries: {result['total_entries']}")
            print(f"  Duration: {result['duration']:.1f} seconds")
            print(f"\n  First 3 entries:")
            for entry in result['transcript'][:3]:
                print(f"    [{entry['start']:.1f}s] {entry['text'][:60]}...")
        except Exception as e:
            print(f"\n✗ Error: {e}")
    
    print("\n" + "=" * 60)
    print("SubtitleExtractor test complete!")

