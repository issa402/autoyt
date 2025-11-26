"""
Basic Usage Example for AutoYT

This script demonstrates how to use AutoYT to analyze a YouTube video.
"""

import sys
import os

# Add parent directory to path to import src modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.main import AutoYT


def example_1_basic_analysis():
    """Example 1: Basic video analysis."""
    print("=" * 70)
    print("Example 1: Basic Video Analysis")
    print("=" * 70)
    
    # Initialize AutoYT
    autoyt = AutoYT()
    
    # Example video URL (replace with your own)
    video_url = "https://www.youtube.com/watch?v=7t2alSnE2-I"
    
    # Analyze the video
    results = autoyt.analyze_video(video_url)
    
    # Display results
    autoyt.display_results(results)
    
    return results


def example_2_save_results():
    """Example 2: Analyze and save results to file."""
    print("\n" + "=" * 70)
    print("Example 2: Analyze and Save Results")
    print("=" * 70)
    
    autoyt = AutoYT()
    
    # Get video URL from user
    video_url = input("\nEnter YouTube video URL: ").strip()
    
    if not video_url:
        print("No URL provided.")
        return
    
    # Analyze
    results = autoyt.analyze_video(video_url)
    
    # Display
    autoyt.display_results(results)
    
    # Save to file
    output_file = f"results_{results['video_id']}.json"
    autoyt.save_results(results, output_file)


def example_3_process_transitions():
    """Example 3: Process each transition individually."""
    print("\n" + "=" * 70)
    print("Example 3: Process Transitions Individually")
    print("=" * 70)
    
    autoyt = AutoYT()
    
    video_url = input("\nEnter YouTube video URL: ").strip()
    
    if not video_url:
        print("No URL provided.")
        return
    
    # Analyze
    results = autoyt.analyze_video(video_url, verbose=False)
    
    print(f"\nFound {results['total_transitions']} transitions\n")
    
    # Process each transition
    for i, transition in enumerate(results['transitions'], 1):
        print(f"\n{'=' * 70}")
        print(f"Transition {i}: {transition['new_topic']}")
        print(f"{'=' * 70}")
        
        print(f"\nTimestamp: {transition['timestamp']:.1f}s")
        print(f"Keywords: {', '.join(transition['keywords'][:3])}")
        
        print(f"\nSummary:")
        print(f"{transition['summary']}")
        
        print(f"\nTop 3 Recommendations:")
        for j, rec in enumerate(transition['recommendations'][:3], 1):
            print(f"{j}. {rec['title']}")
            print(f"   {rec['url']}")
        
        # Wait for user to continue
        if i < len(results['transitions']):
            input("\nPress Enter to see next transition...")


def example_4_custom_configuration():
    """Example 4: Using custom configuration."""
    print("\n" + "=" * 70)
    print("Example 4: Custom Configuration")
    print("=" * 70)
    
    # You can modify config values before initializing AutoYT
    from src.config import config
    
    print("\nCurrent Configuration:")
    print(f"  Similarity Threshold: {config.TOPIC_SIMILARITY_THRESHOLD}")
    print(f"  Segment Duration: {config.SEGMENT_DURATION_SECONDS}s")
    print(f"  Max Recommendations: {config.MAX_RECOMMENDED_VIDEOS}")
    
    # Modify configuration
    print("\nModifying configuration...")
    config.TOPIC_SIMILARITY_THRESHOLD = 0.65  # More sensitive
    config.SEGMENT_DURATION_SECONDS = 45      # Longer segments
    config.MAX_RECOMMENDED_VIDEOS = 3         # Fewer recommendations
    
    print("\nNew Configuration:")
    print(f"  Similarity Threshold: {config.TOPIC_SIMILARITY_THRESHOLD}")
    print(f"  Segment Duration: {config.SEGMENT_DURATION_SECONDS}s")
    print(f"  Max Recommendations: {config.MAX_RECOMMENDED_VIDEOS}")
    
    # Initialize with new config
    autoyt = AutoYT()
    
    video_url = input("\nEnter YouTube video URL: ").strip()
    
    if video_url:
        results = autoyt.analyze_video(video_url)
        autoyt.display_results(results)


def example_5_batch_processing():
    """Example 5: Process multiple videos."""
    print("\n" + "=" * 70)
    print("Example 5: Batch Processing")
    print("=" * 70)
    
    autoyt = AutoYT()
    
    # List of video URLs to process
    video_urls = []
    
    print("\nEnter video URLs (one per line, empty line to finish):")
    while True:
        url = input("> ").strip()
        if not url:
            break
        video_urls.append(url)
    
    if not video_urls:
        print("No URLs provided.")
        return
    
    print(f"\nProcessing {len(video_urls)} videos...\n")
    
    all_results = []
    
    for i, url in enumerate(video_urls, 1):
        print(f"\n{'=' * 70}")
        print(f"Processing video {i}/{len(video_urls)}")
        print(f"{'=' * 70}")
        
        try:
            results = autoyt.analyze_video(url, verbose=True)
            all_results.append(results)
            
            print(f"\n✓ Video {i} complete: {results['total_transitions']} transitions found")
        
        except Exception as e:
            print(f"\n✗ Error processing video {i}: {e}")
            continue
    
    # Summary
    print(f"\n{'=' * 70}")
    print("BATCH PROCESSING SUMMARY")
    print(f"{'=' * 70}")
    print(f"Total videos processed: {len(all_results)}/{len(video_urls)}")
    print(f"Total transitions found: {sum(r['total_transitions'] for r in all_results)}")
    
    # Save all results
    import json
    from datetime import datetime
    
    output_file = f"batch_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)
    
    print(f"\n✓ All results saved to: {output_file}")


def main():
    """Main function to run examples."""
    print("=" * 70)
    print("AutoYT - Basic Usage Examples")
    print("=" * 70)
    
    print("\nAvailable Examples:")
    print("1. Basic video analysis")
    print("2. Analyze and save results")
    print("3. Process transitions individually")
    print("4. Custom configuration")
    print("5. Batch processing")
    print("0. Exit")
    
    while True:
        choice = input("\nSelect example (0-5): ").strip()
        
        if choice == '0':
            print("Goodbye!")
            break
        elif choice == '1':
            try:
                example_1_basic_analysis()
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '2':
            try:
                example_2_save_results()
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '3':
            try:
                example_3_process_transitions()
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '4':
            try:
                example_4_custom_configuration()
            except Exception as e:
                print(f"Error: {e}")
        elif choice == '5':
            try:
                example_5_batch_processing()
            except Exception as e:
                print(f"Error: {e}")
        else:
            print("Invalid choice. Please select 0-5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

