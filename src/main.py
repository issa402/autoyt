"""
AutoYT Main Application

Orchestrates all modules to analyze YouTube videos for topic transitions,
recommend related videos, and generate contextual summaries.
"""

import os
import json
from typing import Dict, Optional
from datetime import datetime

from config import config
from extractors.subtitle_extractor import SubtitleExtractor
from processors.text_segmenter import TextSegmenter
from analyzers.topic_detector import TopicDetector
from recommenders.youtube_recommender import YouTubeRecommender
from generators.summary_generator import SummaryGenerator


class AutoYT:
    """Main application class for automated YouTube analysis."""
    
    def __init__(self):
        """Initialize AutoYT with all required modules."""
        print("=" * 70)
        print("Initializing AutoYT - YouTube Topic Analysis System")
        print("=" * 70)
        
        # Validate configuration
        is_valid, errors = config.validate()
        if not is_valid:
            print("\n❌ Configuration Errors:")
            for error in errors:
                print(f"  - {error}")
            raise ValueError("Invalid configuration. Please check your .env file")
        
        print("\n✓ Configuration validated")
        
        # Initialize modules
        print("\nInitializing modules...")
        
        self.subtitle_extractor = SubtitleExtractor()
        print("  ✓ SubtitleExtractor ready")
        
        self.text_segmenter = TextSegmenter(
            window_size=config.SEGMENT_DURATION_SECONDS
        )
        print(f"  ✓ TextSegmenter ready (window: {config.SEGMENT_DURATION_SECONDS}s)")
        
        self.topic_detector = TopicDetector(
            similarity_threshold=config.TOPIC_SIMILARITY_THRESHOLD,
            min_keywords=config.MIN_TOPIC_KEYWORDS
        )
        print(f"  ✓ TopicDetector ready (threshold: {config.TOPIC_SIMILARITY_THRESHOLD})")
        
        self.recommender = YouTubeRecommender(
            api_key=config.YOUTUBE_API_KEY
        )
        print("  ✓ YouTubeRecommender ready")
        
        # Determine API key for summary generator
        if config.LLM_PROVIDER == 'openai':
            llm_api_key = config.OPENAI_API_KEY
        elif config.LLM_PROVIDER == 'anthropic':
            llm_api_key = config.ANTHROPIC_API_KEY
        else:
            llm_api_key = None
        
        self.summary_generator = SummaryGenerator(
            provider=config.LLM_PROVIDER,
            api_key=llm_api_key
        )
        print(f"  ✓ SummaryGenerator ready (provider: {config.LLM_PROVIDER})")
        
        print("\n" + "=" * 70)
        print("✓ AutoYT initialized successfully!")
        print("=" * 70)
    
    def analyze_video(self, video_url: str, verbose: bool = True) -> Dict:
        """
        Analyze a YouTube video for topic transitions.
        
        Args:
            video_url: YouTube video URL or video ID
            verbose: Print progress messages
        
        Returns:
            Dictionary with analysis results:
                - video_url: Input URL
                - video_id: Extracted video ID
                - total_segments: Number of segments created
                - total_transitions: Number of topic transitions found
                - transitions: List of transition data with recommendations and summaries
                - analysis_time: Time taken for analysis
        """
        start_time = datetime.now()
        
        if verbose:
            print(f"\n🎥 Analyzing video: {video_url}")
            print("=" * 70)
        
        # Step 1: Extract subtitles
        if verbose:
            print("\n📝 Step 1/5: Extracting subtitles...")
        
        try:
            subtitle_data = self.subtitle_extractor.get_transcript_with_metadata(video_url)
            subtitles = subtitle_data['transcript']
            video_id = subtitle_data['video_id']
            
            if verbose:
                print(f"  ✓ Found {len(subtitles)} subtitle entries")
                print(f"  ✓ Video duration: ~{subtitle_data['duration']:.1f} seconds")
        except Exception as e:
            raise Exception(f"Failed to extract subtitles: {e}")
        
        # Step 2: Segment text
        if verbose:
            print("\n✂️  Step 2/5: Segmenting text...")
        
        segments = self.text_segmenter.create_segments(subtitles)
        
        if verbose:
            print(f"  ✓ Created {len(segments)} segments")
            stats = self.text_segmenter.get_statistics(segments)
            print(f"  ✓ Avg subtitles per segment: {stats['avg_subtitles_per_segment']:.1f}")
        
        # Step 3: Detect topic transitions
        if verbose:
            print("\n🔍 Step 3/5: Detecting topic transitions...")
        
        transitions = self.topic_detector.detect_transitions(segments)
        
        if verbose:
            print(f"  ✓ Found {len(transitions)} topic transitions")
        
        if not transitions:
            if verbose:
                print("\n  ℹ️  No topic transitions detected.")
                print("  Try adjusting TOPIC_SIMILARITY_THRESHOLD in .env")
            
            return {
                'video_url': video_url,
                'video_id': video_id,
                'total_segments': len(segments),
                'total_transitions': 0,
                'transitions': [],
                'analysis_time': (datetime.now() - start_time).total_seconds()
            }
        
        # Step 4: Get recommendations for each transition
        if verbose:
            print(f"\n🎬 Step 4/5: Finding related videos...")
        
        for i, transition in enumerate(transitions, 1):
            if verbose:
                print(f"  Processing transition {i}/{len(transitions)}: {transition['new_topic']}")
            
            try:
                recommendations = self.recommender.recommend(
                    transition['new_keywords'],
                    max_recommendations=config.MAX_RECOMMENDED_VIDEOS
                )
                transition['recommendations'] = recommendations
                
                if verbose:
                    print(f"    ✓ Found {len(recommendations)} recommendations")
            except Exception as e:
                print(f"    ⚠️  Error getting recommendations: {e}")
                transition['recommendations'] = []
        
        # Step 5: Generate summaries
        if verbose:
            print(f"\n✍️  Step 5/5: Generating summaries...")
        
        for i, transition in enumerate(transitions, 1):
            if verbose:
                print(f"  Generating summary {i}/{len(transitions)}...")
            
            try:
                summary = self.summary_generator.generate(transition)
                transition['summary'] = summary
            except Exception as e:
                print(f"    ⚠️  Error generating summary: {e}")
                transition['summary'] = f"Topic transition: {transition['old_topic']} → {transition['new_topic']}"
        
        # Prepare results
        results = {
            'video_url': video_url,
            'video_id': video_id,
            'total_segments': len(segments),
            'total_transitions': len(transitions),
            'transitions': self._format_transitions(transitions),
            'analysis_time': (datetime.now() - start_time).total_seconds()
        }
        
        if verbose:
            print("\n" + "=" * 70)
            print(f"✓ Analysis complete in {results['analysis_time']:.1f} seconds!")
            print("=" * 70)
        
        return results
    
    def _format_transitions(self, transitions: list) -> list:
        """Format transitions for output (remove large segment data)."""
        formatted = []
        
        for transition in transitions:
            formatted.append({
                'timestamp': transition['timestamp'],
                'old_topic': transition['old_topic'],
                'new_topic': transition['new_topic'],
                'similarity_score': transition['similarity_score'],
                'keywords': [kw[0] for kw in transition['new_keywords']],
                'summary': transition.get('summary', ''),
                'recommendations': transition.get('recommendations', [])
            })
        
        return formatted
    
    def display_results(self, results: Dict):
        """Display results in a formatted way."""
        print("\n" + "=" * 70)
        print("📊 ANALYSIS RESULTS")
        print("=" * 70)
        print(f"\nVideo: {results['video_url']}")
        print(f"Video ID: {results['video_id']}")
        print(f"Total Segments: {results['total_segments']}")
        print(f"Topic Transitions: {results['total_transitions']}")
        print(f"Analysis Time: {results['analysis_time']:.1f}s")
        
        if not results['transitions']:
            print("\nNo topic transitions detected.")
            return
        
        for i, transition in enumerate(results['transitions'], 1):
            print(f"\n{'─' * 70}")
            print(f"🎯 TRANSITION #{i}")
            print(f"{'─' * 70}")
            print(f"⏱️  Timestamp: {transition['timestamp']:.1f}s")
            print(f"📌 Topic Change: {transition['old_topic']} → {transition['new_topic']}")
            print(f"🔑 Keywords: {', '.join(transition['keywords'][:5])}")
            print(f"📊 Similarity Score: {transition['similarity_score']:.3f}")
            
            print(f"\n💡 Summary:")
            print(f"   {transition['summary']}")
            
            print(f"\n🎬 Recommended Videos:")
            if transition['recommendations']:
                for j, rec in enumerate(transition['recommendations'], 1):
                    print(f"   {j}. [{rec['relevance_score']:.1f}%] {rec['title']}")
                    print(f"      {rec['url']}")
                    print(f"      Channel: {rec['channel']}")
            else:
                print("   No recommendations available")
        
        print("\n" + "=" * 70)
    
    def save_results(self, results: Dict, output_file: str):
        """Save results to JSON file."""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"\n✓ Results saved to: {output_file}")
        except Exception as e:
            print(f"\n✗ Error saving results: {e}")


def main():
    """Main entry point."""
    try:
        # Initialize AutoYT
        autoyt = AutoYT()
        
        # Get video URL from user
        print("\n" + "=" * 70)
        video_url = input("Enter YouTube video URL: ").strip()
        
        if not video_url:
            print("No URL provided. Exiting.")
            return
        
        # Analyze video
        results = autoyt.analyze_video(video_url)
        
        # Display results
        autoyt.display_results(results)
        
        # Ask to save results
        save = input("\nSave results to JSON? (y/n): ").strip().lower()
        if save == 'y':
            output_file = f"analysis_{results['video_id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            autoyt.save_results(results, output_file)
    
    except KeyboardInterrupt:
        print("\n\nAnalysis interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

