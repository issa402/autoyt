"""
Text Segmenter Module

Segments subtitles into time-based chunks for topic analysis.
Uses a sliding window approach to create overlapping segments.
"""

from typing import List, Dict


class TextSegmenter:
    """Segment subtitles into time-based chunks."""
    
    def __init__(self, window_size: int = 30, overlap: int = 0):
        """
        Initialize the TextSegmenter.
        
        Args:
            window_size: Duration of each segment in seconds (default: 30)
            overlap: Overlap between segments in seconds (default: 0)
        """
        if window_size < 10:
            raise ValueError("window_size must be at least 10 seconds")
        
        if overlap < 0 or overlap >= window_size:
            raise ValueError("overlap must be >= 0 and < window_size")
        
        self.window_size = window_size
        self.overlap = overlap
    
    def create_segments(self, subtitles: List[Dict]) -> List[Dict]:
        """
        Group subtitles into time-based segments.
        
        Args:
            subtitles: List of subtitle dictionaries with 'start', 'duration', 'text'
        
        Returns:
            List of segment dictionaries with:
                - 'start': Segment start time (float)
                - 'end': Segment end time (float)
                - 'text': Combined text from all subtitles in segment (str)
                - 'subtitles': List of subtitle entries in this segment
                - 'subtitle_count': Number of subtitles in segment
        """
        if not subtitles:
            return []
        
        segments = []
        current_start = 0
        step_size = self.window_size - self.overlap
        
        # Get the total duration of the video
        last_subtitle = subtitles[-1]
        total_duration = last_subtitle['start'] + last_subtitle['duration']
        
        # Create segments
        while current_start < total_duration:
            current_end = current_start + self.window_size
            
            # Collect subtitles that fall within this segment
            segment_subtitles = []
            segment_text_parts = []
            
            for subtitle in subtitles:
                sub_start = subtitle['start']
                sub_end = sub_start + subtitle['duration']
                
                # Check if subtitle overlaps with current segment
                if sub_start < current_end and sub_end > current_start:
                    segment_subtitles.append(subtitle)
                    segment_text_parts.append(subtitle['text'])
            
            # Only create segment if it has content
            if segment_subtitles:
                segment = {
                    'start': current_start,
                    'end': current_end,
                    'text': ' '.join(segment_text_parts),
                    'subtitles': segment_subtitles,
                    'subtitle_count': len(segment_subtitles)
                }
                segments.append(segment)
            
            # Move to next segment
            current_start += step_size
            
            # Break if we've passed the last subtitle
            if current_start > total_duration:
                break
        
        return segments
    
    def get_segment_at_time(
        self,
        segments: List[Dict],
        timestamp: float
    ) -> Dict | None:
        """
        Get the segment that contains a specific timestamp.
        
        Args:
            segments: List of segments from create_segments()
            timestamp: Time in seconds
        
        Returns:
            Segment dictionary or None if not found
        """
        for segment in segments:
            if segment['start'] <= timestamp < segment['end']:
                return segment
        return None
    
    def merge_segments(
        self,
        segments: List[Dict],
        indices: List[int]
    ) -> Dict:
        """
        Merge multiple segments into one.
        
        Args:
            segments: List of segments
            indices: List of segment indices to merge
        
        Returns:
            Merged segment dictionary
        """
        if not indices:
            raise ValueError("indices cannot be empty")
        
        # Sort indices
        indices = sorted(indices)
        
        # Get segments to merge
        to_merge = [segments[i] for i in indices if i < len(segments)]
        
        if not to_merge:
            raise ValueError("No valid segments found at given indices")
        
        # Merge
        merged = {
            'start': to_merge[0]['start'],
            'end': to_merge[-1]['end'],
            'text': ' '.join(seg['text'] for seg in to_merge),
            'subtitles': [],
            'subtitle_count': 0
        }
        
        # Combine all subtitles (removing duplicates)
        seen_starts = set()
        for segment in to_merge:
            for subtitle in segment['subtitles']:
                if subtitle['start'] not in seen_starts:
                    merged['subtitles'].append(subtitle)
                    seen_starts.add(subtitle['start'])
        
        merged['subtitle_count'] = len(merged['subtitles'])
        
        return merged
    
    def get_statistics(self, segments: List[Dict]) -> Dict:
        """
        Get statistics about the segments.
        
        Args:
            segments: List of segments
        
        Returns:
            Dictionary with statistics
        """
        if not segments:
            return {
                'total_segments': 0,
                'total_duration': 0,
                'avg_segment_length': 0,
                'avg_subtitles_per_segment': 0,
                'total_subtitles': 0
            }
        
        total_subtitles = sum(seg['subtitle_count'] for seg in segments)
        total_duration = segments[-1]['end']
        
        return {
            'total_segments': len(segments),
            'total_duration': total_duration,
            'avg_segment_length': self.window_size,
            'avg_subtitles_per_segment': total_subtitles / len(segments),
            'total_subtitles': total_subtitles,
            'window_size': self.window_size,
            'overlap': self.overlap
        }


if __name__ == "__main__":
    # Test the segmenter
    print("Testing TextSegmenter...")
    print("=" * 60)
    
    # Create sample subtitles
    sample_subtitles = [
        {'start': 0.0, 'duration': 3.0, 'text': 'Welcome to this tutorial'},
        {'start': 3.0, 'duration': 4.0, 'text': 'Today we will learn about FastAPI'},
        {'start': 7.0, 'duration': 3.5, 'text': 'FastAPI is a modern web framework'},
        {'start': 10.5, 'duration': 4.0, 'text': 'It is built on top of Starlette'},
        {'start': 14.5, 'duration': 3.0, 'text': 'And uses Pydantic for data validation'},
        {'start': 17.5, 'duration': 4.5, 'text': 'Now let us talk about async programming'},
        {'start': 22.0, 'duration': 3.0, 'text': 'Async allows concurrent execution'},
        {'start': 25.0, 'duration': 4.0, 'text': 'Using async and await keywords'},
        {'start': 29.0, 'duration': 3.5, 'text': 'This makes FastAPI very fast'},
        {'start': 32.5, 'duration': 4.0, 'text': 'Let us see an example'},
    ]
    
    print("\n1. Testing Basic Segmentation (30s window):")
    segmenter = TextSegmenter(window_size=30)
    segments = segmenter.create_segments(sample_subtitles)
    
    print(f"Created {len(segments)} segments:")
    for i, segment in enumerate(segments, 1):
        print(f"\nSegment {i}:")
        print(f"  Time: {segment['start']:.1f}s - {segment['end']:.1f}s")
        print(f"  Subtitles: {segment['subtitle_count']}")
        print(f"  Text: {segment['text'][:80]}...")
    
    print("\n2. Testing Statistics:")
    stats = segmenter.get_statistics(segments)
    print(f"Total Segments: {stats['total_segments']}")
    print(f"Total Duration: {stats['total_duration']:.1f}s")
    print(f"Avg Subtitles per Segment: {stats['avg_subtitles_per_segment']:.1f}")
    
    print("\n3. Testing Segment Lookup:")
    test_time = 15.0
    segment = segmenter.get_segment_at_time(segments, test_time)
    if segment:
        print(f"Segment at {test_time}s: {segment['start']:.1f}s - {segment['end']:.1f}s")
    
    print("\n4. Testing with Overlap (30s window, 10s overlap):")
    segmenter_overlap = TextSegmenter(window_size=30, overlap=10)
    segments_overlap = segmenter_overlap.create_segments(sample_subtitles)
    print(f"Created {len(segments_overlap)} segments with overlap")
    
    print("\n" + "=" * 60)
    print("TextSegmenter test complete!")

