#!/usr/bin/env python3
"""
Test that all modules can be imported correctly.

This tests the actual Python import system without requiring external dependencies.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("=" * 70)
print("Testing Module Imports")
print("=" * 70)

errors = []
warnings = []
passed = []

def test_import(module_name, description):
    """Test importing a module."""
    try:
        __import__(module_name)
        print(f"✓ {description}")
        passed.append(description)
        return True
    except ImportError as e:
        # Check if it's a missing external dependency
        error_msg = str(e)
        if any(dep in error_msg for dep in ['dotenv', 'youtube_transcript_api', 'sentence_transformers', 
                                              'keybert', 'sklearn', 'googleapiclient', 'openai', 
                                              'anthropic', 'ollama', 'torch', 'transformers']):
            print(f"⚠ {description} - Missing external dependency (expected)")
            warnings.append((description, error_msg))
            return True  # This is expected
        else:
            print(f"✗ {description} - {error_msg}")
            errors.append((description, error_msg))
            return False
    except Exception as e:
        print(f"✗ {description} - Unexpected error: {e}")
        errors.append((description, str(e)))
        return False

# Test basic package structure
print("\n" + "=" * 70)
print("TEST 1: Package Structure")
print("=" * 70)

test_import('src', 'src package')
test_import('src.extractors', 'extractors package')
test_import('src.processors', 'processors package')
test_import('src.analyzers', 'analyzers package')
test_import('src.recommenders', 'recommenders package')
test_import('src.generators', 'generators package')
test_import('src.utils', 'utils package')

# Test individual modules (these will fail on external dependencies, which is OK)
print("\n" + "=" * 70)
print("TEST 2: Individual Modules")
print("=" * 70)

test_import('src.config', 'config module')
test_import('src.extractors.subtitle_extractor', 'subtitle_extractor module')
test_import('src.processors.text_segmenter', 'text_segmenter module')
test_import('src.analyzers.topic_detector', 'topic_detector module')
test_import('src.recommenders.youtube_recommender', 'youtube_recommender module')
test_import('src.generators.summary_generator', 'summary_generator module')
test_import('src.main', 'main module')

# Test that we can access classes (if imports succeeded)
print("\n" + "=" * 70)
print("TEST 3: Class Accessibility")
print("=" * 70)

try:
    from src.extractors.subtitle_extractor import SubtitleExtractor
    print("✓ Can import SubtitleExtractor class")
    passed.append("SubtitleExtractor class import")
except Exception as e:
    if 'youtube_transcript_api' in str(e):
        print("⚠ SubtitleExtractor - Missing youtube_transcript_api (expected)")
        warnings.append(("SubtitleExtractor class", str(e)))
    else:
        print(f"✗ Cannot import SubtitleExtractor: {e}")
        errors.append(("SubtitleExtractor class", str(e)))

try:
    from src.processors.text_segmenter import TextSegmenter
    print("✓ Can import TextSegmenter class")
    passed.append("TextSegmenter class import")
    
    # Test instantiation
    segmenter = TextSegmenter()
    print("✓ Can instantiate TextSegmenter")
    passed.append("TextSegmenter instantiation")
except Exception as e:
    print(f"✗ Cannot import/instantiate TextSegmenter: {e}")
    errors.append(("TextSegmenter class", str(e)))

try:
    from src.analyzers.topic_detector import TopicDetector
    print("✓ Can import TopicDetector class")
    passed.append("TopicDetector class import")
except Exception as e:
    if any(dep in str(e) for dep in ['sentence_transformers', 'keybert', 'sklearn']):
        print("⚠ TopicDetector - Missing ML dependencies (expected)")
        warnings.append(("TopicDetector class", str(e)))
    else:
        print(f"✗ Cannot import TopicDetector: {e}")
        errors.append(("TopicDetector class", str(e)))

try:
    from src.recommenders.youtube_recommender import YouTubeRecommender
    print("✓ Can import YouTubeRecommender class")
    passed.append("YouTubeRecommender class import")
except Exception as e:
    if 'googleapiclient' in str(e):
        print("⚠ YouTubeRecommender - Missing googleapiclient (expected)")
        warnings.append(("YouTubeRecommender class", str(e)))
    else:
        print(f"✗ Cannot import YouTubeRecommender: {e}")
        errors.append(("YouTubeRecommender class", str(e)))

try:
    from src.generators.summary_generator import SummaryGenerator
    print("✓ Can import SummaryGenerator class")
    passed.append("SummaryGenerator class import")
except Exception as e:
    if any(dep in str(e) for dep in ['openai', 'anthropic', 'ollama']):
        print("⚠ SummaryGenerator - Missing LLM dependencies (expected)")
        warnings.append(("SummaryGenerator class", str(e)))
    else:
        print(f"✗ Cannot import SummaryGenerator: {e}")
        errors.append(("SummaryGenerator class", str(e)))

try:
    from src.main import AutoYT
    print("✓ Can import AutoYT class")
    passed.append("AutoYT class import")
except Exception as e:
    if any(dep in str(e) for dep in ['dotenv', 'youtube_transcript_api', 'sentence_transformers']):
        print("⚠ AutoYT - Missing dependencies (expected)")
        warnings.append(("AutoYT class", str(e)))
    else:
        print(f"✗ Cannot import AutoYT: {e}")
        errors.append(("AutoYT class", str(e)))

# Summary
print("\n" + "=" * 70)
print("IMPORT TEST SUMMARY")
print("=" * 70)
print(f"✓ Passed: {len(passed)}")
print(f"⚠ Warnings (expected): {len(warnings)}")
print(f"✗ Errors (unexpected): {len(errors)}")

if errors:
    print("\n" + "=" * 70)
    print("UNEXPECTED ERRORS")
    print("=" * 70)
    for desc, error in errors:
        print(f"\n✗ {desc}")
        print(f"  Error: {error}")
    print("\n❌ IMPORT TESTS FAILED")
    print("There are structural issues with the code that need to be fixed.")
    sys.exit(1)
else:
    print("\n" + "=" * 70)
    print("✅ ALL IMPORT TESTS PASSED")
    print("=" * 70)
    print("\nThe module structure is correct!")
    print("Warnings about missing dependencies are expected until you run:")
    print("  pip3 install -r requirements.txt")
    sys.exit(0)

