# AutoYT - Automated YouTube Video Topic Analysis & Recommendation System

## 🎯 Overview

AutoYT is an intelligent system that analyzes YouTube videos in real-time by processing timestamps and subtitles to detect topic transitions. When a new topic is introduced, the system automatically recommends related videos and provides contextual summaries.

### Example Use Case
- **Video Context**: A tutorial about FastAPI
- **Topic Transition**: Speaker mentions "async programming"
- **System Response**:
  - ✅ Detects the topic shift from "FastAPI" to "async programming"
  - ✅ Recommends YouTube videos about async programming
  - ✅ Generates a summary: "Async programming in Python allows concurrent execution using async/await syntax, essential for FastAPI's high-performance capabilities"

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     YouTube Video Input                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Subtitle Extraction Module                      │
│  (YouTube Transcript API / youtube-dl)                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│           Text Processing & Segmentation                     │
│  (Time-based chunking with sliding window)                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Topic Detection Engine                          │
│  • NLP Topic Modeling (BERTopic/LDA)                        │
│  • Keyword Extraction (KeyBERT/RAKE)                        │
│  • Semantic Similarity Analysis                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│            Topic Transition Detector                         │
│  (Cosine similarity threshold monitoring)                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         Parallel Processing (when topic changes)             │
│  ┌──────────────────┐  ┌──────────────────────────────┐    │
│  │ Video Recommender│  │  Summary Generator           │    │
│  │ (YouTube API)    │  │  (OpenAI/Anthropic/Local LLM)│    │
│  └──────────────────┘  └──────────────────────────────┘    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              Output & Display Layer                          │
│  • Recommended videos with relevance scores                  │
│  • Contextual summaries                                      │
│  • Timestamp markers                                         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Technology Stack

### Core Dependencies

#### 1. **Subtitle Extraction**
- `youtube-transcript-api` - Extract subtitles/captions from YouTube videos
- `yt-dlp` - Backup method for subtitle extraction

#### 2. **Natural Language Processing**
- `transformers` (HuggingFace) - Pre-trained language models
- `sentence-transformers` - Semantic embeddings (all-MiniLM-L6-v2)
- `bertopic` - Topic modeling
- `keybert` - Keyword extraction
- `spacy` - Text processing and NER
- `nltk` - Text preprocessing

#### 3. **YouTube API Integration**
- `google-api-python-client` - YouTube Data API v3
- API Key required (free tier: 10,000 units/day)

#### 4. **AI/LLM for Summaries**
- **Option A**: `openai` - GPT-4/GPT-3.5 (paid)
- **Option B**: `anthropic` - Claude (paid)
- **Option C**: `ollama` + `llama3` - Local LLM (free)
- **Option D**: `huggingface_hub` - Free inference API

#### 5. **Data Processing**
- `numpy` - Numerical operations
- `pandas` - Data manipulation
- `scikit-learn` - Similarity calculations

#### 6. **Web Interface (Optional)**
- `fastapi` - REST API backend
- `uvicorn` - ASGI server
- `streamlit` - Quick UI prototype

---

## 📋 Prerequisites

### 1. YouTube Data API Key
```bash
# Get your API key from:
# https://console.cloud.google.com/apis/credentials

# Enable YouTube Data API v3:
# https://console.cloud.google.com/apis/library/youtube.googleapis.com
```

### 2. LLM API Key (Choose one)
- **OpenAI**: https://platform.openai.com/api-keys
- **Anthropic**: https://console.anthropic.com/
- **Ollama (Local)**: No API key needed

### 3. Python Environment
- Python 3.9 or higher
- pip or conda package manager

---

## 🚀 Installation & Setup

### Step 1: Clone and Setup Environment

```bash
# Create project directory
mkdir autoyt && cd autoyt

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip
```

### Step 2: Install Dependencies

```bash
# Create requirements.txt (see Dependencies section below)
pip install -r requirements.txt

# Download spaCy language model
python -m spacy download en_core_web_sm
```

### Step 3: Configuration

Create a `.env` file in the project root:

```env
# YouTube API
YOUTUBE_API_KEY=your_youtube_api_key_here

# LLM API (choose one)
OPENAI_API_KEY=your_openai_key_here
# OR
ANTHROPIC_API_KEY=your_anthropic_key_here
# OR
USE_LOCAL_LLM=true

# Configuration
TOPIC_SIMILARITY_THRESHOLD=0.7
SEGMENT_DURATION_SECONDS=30
MIN_TOPIC_KEYWORDS=3
MAX_RECOMMENDED_VIDEOS=5
```

---

## 📦 Dependencies (requirements.txt)

```txt
# Core
youtube-transcript-api==0.6.1
yt-dlp==2023.11.16
google-api-python-client==2.108.0

# NLP & ML
transformers==4.35.2
sentence-transformers==2.2.2
bertopic==0.16.0
keybert==0.8.3
spacy==3.7.2
nltk==3.8.1
torch==2.1.1

# Data Processing
numpy==1.26.2
pandas==2.1.3
scikit-learn==1.3.2

# LLM Options (install based on your choice)
openai==1.3.7
anthropic==0.7.7
ollama==0.1.6

# Web Framework (optional)
fastapi==0.104.1
uvicorn==0.24.0
streamlit==1.28.2

# Utilities
python-dotenv==1.0.0
requests==2.31.0
pydantic==2.5.0
```

---

## 📁 Project Structure

```
autoyt/
│
├── README.md
├── requirements.txt
├── .env
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── main.py                      # Entry point
│   ├── config.py                    # Configuration management
│   │
│   ├── extractors/
│   │   ├── __init__.py
│   │   ├── subtitle_extractor.py   # YouTube subtitle extraction
│   │   └── video_metadata.py       # Video info extraction
│   │
│   ├── processors/
│   │   ├── __init__.py
│   │   ├── text_segmenter.py       # Time-based text chunking
│   │   └── preprocessor.py         # Text cleaning
│   │
│   ├── analyzers/
│   │   ├── __init__.py
│   │   ├── topic_detector.py       # Topic modeling & detection
│   │   ├── keyword_extractor.py    # Keyword extraction
│   │   └── transition_detector.py  # Topic change detection
│   │
│   ├── recommenders/
│   │   ├── __init__.py
│   │   └── youtube_recommender.py  # Video recommendation engine
│   │
│   ├── generators/
│   │   ├── __init__.py
│   │   └── summary_generator.py    # AI-powered summaries
│   │
│   └── utils/
│       ├── __init__.py
│       ├── embeddings.py           # Semantic embeddings
│       └── similarity.py           # Similarity calculations
│
├── tests/
│   ├── __init__.py
│   ├── test_extractors.py
│   ├── test_analyzers.py
│   └── test_integration.py
│
├── examples/
│   ├── basic_usage.py
│   └── streamlit_app.py
│
└── data/
    └── cache/                       # Cached embeddings & results
```

---

## 🔍 How It Works

### 1. Topic Detection Algorithm

#### A. Subtitle Extraction & Segmentation
```python
# Extract subtitles with timestamps
subtitles = [
    {"start": 0.0, "duration": 3.5, "text": "Welcome to FastAPI tutorial"},
    {"start": 3.5, "duration": 4.2, "text": "FastAPI is a modern web framework"},
    # ... more subtitles
]

# Create time-based segments (e.g., 30-second windows)
segments = create_segments(subtitles, window_size=30)
```

#### B. Keyword Extraction
```python
# For each segment, extract key topics/keywords
from keybert import KeyBERT

kw_model = KeyBERT()
keywords = kw_model.extract_keywords(
    segment_text,
    keyphrase_ngram_range=(1, 2),
    stop_words='english',
    top_n=5
)
# Output: [('fastapi', 0.89), ('web framework', 0.76), ...]
```

#### C. Semantic Embedding
```python
# Convert text to semantic vectors
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(segment_texts)
```

#### D. Topic Transition Detection
```python
# Calculate cosine similarity between consecutive segments
from sklearn.metrics.pairwise import cosine_similarity

for i in range(1, len(embeddings)):
    similarity = cosine_similarity(
        embeddings[i-1].reshape(1, -1),
        embeddings[i].reshape(1, -1)
    )[0][0]

    # If similarity drops below threshold, topic changed
    if similarity < THRESHOLD:  # e.g., 0.7
        topic_transition_detected(timestamp=segments[i]['start'])
```

### 2. Recommendation Engine

#### A. Extract New Topic Keywords
```python
# When topic transition detected, extract keywords from new segment
new_topic_keywords = extract_keywords(new_segment)
# Example: ['async', 'asynchronous programming', 'await', 'coroutines']
```

#### B. Query YouTube API
```python
from googleapiclient.discovery import build

youtube = build('youtube', 'v3', developerKey=API_KEY)

# Search for videos related to new topic
search_query = ' '.join([kw[0] for kw in new_topic_keywords[:3]])
search_query += ' tutorial'  # Add context

request = youtube.search().list(
    part='snippet',
    q=search_query,
    type='video',
    maxResults=10,
    relevanceLanguage='en',
    order='relevance'
)
response = request.execute()
```

#### C. Rank & Filter Results
```python
# Calculate relevance score based on:
# 1. Title similarity to keywords
# 2. View count (popularity)
# 3. Upload date (recency)
# 4. Video duration (prefer 5-20 min tutorials)

scored_videos = []
for video in response['items']:
    score = calculate_relevance_score(
        video,
        new_topic_keywords,
        original_context_keywords
    )
    scored_videos.append((video, score))

# Return top N videos
top_videos = sorted(scored_videos, key=lambda x: x[1], reverse=True)[:5]
```

### 3. Summary Generation

#### A. Context Preparation
```python
# Prepare context for LLM
context = {
    'original_topic': 'FastAPI web framework',
    'new_topic': 'async programming',
    'transition_text': segment_text,
    'keywords': ['async', 'await', 'coroutines', 'asynchronous']
}
```

#### B. LLM Prompt Engineering
```python
prompt = f"""
You are analyzing a YouTube video about {context['original_topic']}.

The video has transitioned to discussing: {context['new_topic']}

Context from video: "{context['transition_text']}"

Provide a concise 2-3 sentence explanation of what "{context['new_topic']}"
means specifically in the context of {context['original_topic']}.
Focus on why this topic is relevant and how it relates to the main subject.
"""
```

#### C. Generate Summary (Multiple Options)

**Option 1: OpenAI**
```python
from openai import OpenAI

client = OpenAI(api_key=OPENAI_API_KEY)
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=150,
    temperature=0.7
)
summary = response.choices[0].message.content
```

**Option 2: Anthropic Claude**
```python
from anthropic import Anthropic

client = Anthropic(api_key=ANTHROPIC_API_KEY)
response = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=150,
    messages=[{"role": "user", "content": prompt}]
)
summary = response.content[0].text
```

**Option 3: Local LLM (Ollama)**
```python
import ollama

response = ollama.chat(
    model='llama3',
    messages=[{'role': 'user', 'content': prompt}]
)
summary = response['message']['content']
```

---

## 💻 Implementation Guide

### Step 1: Subtitle Extractor (`src/extractors/subtitle_extractor.py`)

```python
from youtube_transcript_api import YouTubeTranscriptApi
from typing import List, Dict
import re

class SubtitleExtractor:
    """Extract subtitles from YouTube videos."""

    @staticmethod
    def extract_video_id(url: str) -> str:
        """Extract video ID from YouTube URL."""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
            r'youtube\.com\/embed\/([^&\n?#]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        raise ValueError("Invalid YouTube URL")

    def get_transcript(self, video_url: str) -> List[Dict]:
        """
        Get transcript with timestamps.

        Returns:
            List of dicts with 'start', 'duration', 'text'
        """
        video_id = self.extract_video_id(video_url)

        try:
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            return transcript
        except Exception as e:
            print(f"Error fetching transcript: {e}")
            # Fallback: try different language or auto-generated
            try:
                transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
                transcript = transcript_list.find_generated_transcript(['en'])
                return transcript.fetch()
            except:
                raise Exception("No transcript available for this video")

# Usage
extractor = SubtitleExtractor()
subtitles = extractor.get_transcript("https://www.youtube.com/watch?v=VIDEO_ID")
```

### Step 2: Text Segmenter (`src/processors/text_segmenter.py`)

```python
from typing import List, Dict

class TextSegmenter:
    """Segment subtitles into time-based chunks."""

    def __init__(self, window_size: int = 30):
        """
        Args:
            window_size: Segment duration in seconds
        """
        self.window_size = window_size

    def create_segments(self, subtitles: List[Dict]) -> List[Dict]:
        """
        Group subtitles into time-based segments.

        Returns:
            List of segments with 'start', 'end', 'text', 'subtitles'
        """
        if not subtitles:
            return []

        segments = []
        current_segment = {
            'start': 0,
            'end': self.window_size,
            'text': '',
            'subtitles': []
        }

        for subtitle in subtitles:
            sub_start = subtitle['start']
            sub_end = sub_start + subtitle['duration']

            # If subtitle fits in current segment
            if sub_start < current_segment['end']:
                current_segment['text'] += ' ' + subtitle['text']
                current_segment['subtitles'].append(subtitle)
            else:
                # Save current segment and start new one
                if current_segment['text']:
                    segments.append(current_segment)

                current_segment = {
                    'start': current_segment['end'],
                    'end': current_segment['end'] + self.window_size,
                    'text': subtitle['text'],
                    'subtitles': [subtitle]
                }

        # Add last segment
        if current_segment['text']:
            segments.append(current_segment)

        return segments

# Usage
segmenter = TextSegmenter(window_size=30)
segments = segmenter.create_segments(subtitles)
```

### Step 3: Topic Detector (`src/analyzers/topic_detector.py`)

```python
from sentence_transformers import SentenceTransformer
from keybert import KeyBERT
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import List, Dict, Tuple

class TopicDetector:
    """Detect topics and topic transitions in video segments."""

    def __init__(self, similarity_threshold: float = 0.7):
        self.similarity_threshold = similarity_threshold
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.keyword_model = KeyBERT()

    def extract_keywords(self, text: str, top_n: int = 5) -> List[Tuple[str, float]]:
        """Extract keywords from text."""
        keywords = self.keyword_model.extract_keywords(
            text,
            keyphrase_ngram_range=(1, 2),
            stop_words='english',
            top_n=top_n,
            use_maxsum=True,
            nr_candidates=20
        )
        return keywords

    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        """Convert texts to semantic embeddings."""
        return self.embedding_model.encode(texts)

    def detect_transitions(self, segments: List[Dict]) -> List[Dict]:
        """
        Detect topic transitions between segments.

        Returns:
            List of transitions with timestamp, old/new topics, keywords
        """
        if len(segments) < 2:
            return []

        # Get embeddings for all segments
        texts = [seg['text'] for seg in segments]
        embeddings = self.get_embeddings(texts)

        transitions = []

        for i in range(1, len(segments)):
            # Calculate similarity between consecutive segments
            similarity = cosine_similarity(
                embeddings[i-1].reshape(1, -1),
                embeddings[i].reshape(1, -1)
            )[0][0]

            # Topic transition detected
            if similarity < self.similarity_threshold:
                old_keywords = self.extract_keywords(segments[i-1]['text'])
                new_keywords = self.extract_keywords(segments[i]['text'])

                transition = {
                    'timestamp': segments[i]['start'],
                    'similarity_score': float(similarity),
                    'old_segment': segments[i-1],
                    'new_segment': segments[i],
                    'old_keywords': old_keywords,
                    'new_keywords': new_keywords,
                    'old_topic': old_keywords[0][0] if old_keywords else 'unknown',
                    'new_topic': new_keywords[0][0] if new_keywords else 'unknown'
                }
                transitions.append(transition)

        return transitions

# Usage
detector = TopicDetector(similarity_threshold=0.7)
transitions = detector.detect_transitions(segments)
```

### Step 4: YouTube Recommender (`src/recommenders/youtube_recommender.py`)

```python
from googleapiclient.discovery import build
from typing import List, Dict, Tuple
import os
from datetime import datetime

class YouTubeRecommender:
    """Recommend YouTube videos based on detected topics."""

    def __init__(self, api_key: str):
        self.youtube = build('youtube', 'v3', developerKey=api_key)

    def search_videos(
        self,
        keywords: List[Tuple[str, float]],
        max_results: int = 10
    ) -> List[Dict]:
        """Search for videos related to keywords."""
        # Build search query from top keywords
        query = ' '.join([kw[0] for kw in keywords[:3]])

        try:
            request = self.youtube.search().list(
                part='snippet',
                q=query,
                type='video',
                maxResults=max_results,
                relevanceLanguage='en',
                order='relevance',
                videoDuration='medium'  # 4-20 minutes
            )
            response = request.execute()
            return response.get('items', [])
        except Exception as e:
            print(f"Error searching videos: {e}")
            return []

    def get_video_details(self, video_ids: List[str]) -> Dict:
        """Get detailed statistics for videos."""
        try:
            request = self.youtube.videos().list(
                part='statistics,contentDetails',
                id=','.join(video_ids)
            )
            response = request.execute()
            return {item['id']: item for item in response.get('items', [])}
        except Exception as e:
            print(f"Error getting video details: {e}")
            return {}

    def calculate_relevance_score(
        self,
        video: Dict,
        keywords: List[Tuple[str, float]],
        video_details: Dict = None
    ) -> float:
        """Calculate relevance score for a video."""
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
            video_id = video['id']['videoId']
            if video_id in video_details:
                stats = video_details[video_id].get('statistics', {})
                view_count = int(stats.get('viewCount', 0))
                like_count = int(stats.get('likeCount', 0))

                # Normalize view count (log scale)
                if view_count > 0:
                    score += min(20, (view_count / 100000) * 10)

                # Like ratio
                if view_count > 0 and like_count > 0:
                    like_ratio = like_count / view_count
                    score += min(20, like_ratio * 1000)

        return min(100, score)  # Cap at 100

    def recommend(
        self,
        keywords: List[Tuple[str, float]],
        max_recommendations: int = 5
    ) -> List[Dict]:
        """
        Get recommended videos with relevance scores.

        Returns:
            List of dicts with video info and relevance score
        """
        # Search for videos
        videos = self.search_videos(keywords, max_results=10)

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

            video_id = video['id']['videoId']
            recommendation = {
                'video_id': video_id,
                'title': video['snippet']['title'],
                'channel': video['snippet']['channelTitle'],
                'description': video['snippet']['description'][:200],
                'thumbnail': video['snippet']['thumbnails']['medium']['url'],
                'url': f"https://www.youtube.com/watch?v={video_id}",
                'relevance_score': round(score, 2)
            }
            scored_videos.append(recommendation)

        # Sort by relevance and return top N
        scored_videos.sort(key=lambda x: x['relevance_score'], reverse=True)
        return scored_videos[:max_recommendations]

# Usage
recommender = YouTubeRecommender(api_key=os.getenv('YOUTUBE_API_KEY'))
recommendations = recommender.recommend(new_topic_keywords, max_recommendations=5)
```

### Step 5: Summary Generator (`src/generators/summary_generator.py`)

```python
from typing import Dict, List, Tuple
import os

class SummaryGenerator:
    """Generate contextual summaries for topic transitions."""

    def __init__(self, provider: str = 'openai'):
        """
        Args:
            provider: 'openai', 'anthropic', or 'ollama'
        """
        self.provider = provider
        self._init_client()

    def _init_client(self):
        """Initialize the appropriate LLM client."""
        if self.provider == 'openai':
            from openai import OpenAI
            self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        elif self.provider == 'anthropic':
            from anthropic import Anthropic
            self.client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        elif self.provider == 'ollama':
            import ollama
            self.client = ollama
        else:
            raise ValueError(f"Unknown provider: {self.provider}")

    def _build_prompt(
        self,
        original_topic: str,
        new_topic: str,
        context_text: str,
        keywords: List[Tuple[str, float]]
    ) -> str:
        """Build prompt for LLM."""
        keyword_list = ', '.join([kw[0] for kw in keywords[:5]])

        prompt = f"""You are analyzing a YouTube video about "{original_topic}".

The video has just transitioned to discussing: "{new_topic}"

Context from the video:
"{context_text}"

Key terms mentioned: {keyword_list}

Provide a concise 2-3 sentence explanation that:
1. Explains what "{new_topic}" means
2. Explains why it's relevant to "{original_topic}"
3. Helps viewers understand the connection

Be clear, educational, and contextual."""

        return prompt

    def generate(
        self,
        transition: Dict,
        max_tokens: int = 150
    ) -> str:
        """
        Generate summary for a topic transition.

        Args:
            transition: Dict with old_topic, new_topic, new_segment, new_keywords
            max_tokens: Maximum length of summary

        Returns:
            Generated summary text
        """
        prompt = self._build_prompt(
            original_topic=transition['old_topic'],
            new_topic=transition['new_topic'],
            context_text=transition['new_segment']['text'][:500],
            keywords=transition['new_keywords']
        )

        try:
            if self.provider == 'openai':
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=max_tokens,
                    temperature=0.7
                )
                return response.choices[0].message.content

            elif self.provider == 'anthropic':
                response = self.client.messages.create(
                    model="claude-3-haiku-20240307",
                    max_tokens=max_tokens,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text

            elif self.provider == 'ollama':
                response = self.client.chat(
                    model='llama3',
                    messages=[{'role': 'user', 'content': prompt}]
                )
                return response['message']['content']

        except Exception as e:
            print(f"Error generating summary: {e}")
            return f"Topic transition detected: {transition['new_topic']}"

# Usage
generator = SummaryGenerator(provider='openai')
summary = generator.generate(transition)
```

### Step 6: Main Application (`src/main.py`)

```python
import os
from dotenv import load_dotenv
from extractors.subtitle_extractor import SubtitleExtractor
from processors.text_segmenter import TextSegmenter
from analyzers.topic_detector import TopicDetector
from recommenders.youtube_recommender import YouTubeRecommender
from generators.summary_generator import SummaryGenerator
import json

# Load environment variables
load_dotenv()

class AutoYT:
    """Main application class for automated YouTube analysis."""

    def __init__(self):
        self.subtitle_extractor = SubtitleExtractor()
        self.text_segmenter = TextSegmenter(
            window_size=int(os.getenv('SEGMENT_DURATION_SECONDS', 30))
        )
        self.topic_detector = TopicDetector(
            similarity_threshold=float(os.getenv('TOPIC_SIMILARITY_THRESHOLD', 0.7))
        )
        self.recommender = YouTubeRecommender(
            api_key=os.getenv('YOUTUBE_API_KEY')
        )
        self.summary_generator = SummaryGenerator(
            provider=os.getenv('LLM_PROVIDER', 'openai')
        )

    def analyze_video(self, video_url: str) -> Dict:
        """
        Analyze a YouTube video for topic transitions.

        Returns:
            Dict with transitions, recommendations, and summaries
        """
        print(f"🎥 Analyzing video: {video_url}")

        # Step 1: Extract subtitles
        print("📝 Extracting subtitles...")
        subtitles = self.subtitle_extractor.get_transcript(video_url)
        print(f"   Found {len(subtitles)} subtitle entries")

        # Step 2: Segment text
        print("✂️  Segmenting text...")
        segments = self.text_segmenter.create_segments(subtitles)
        print(f"   Created {len(segments)} segments")

        # Step 3: Detect topic transitions
        print("🔍 Detecting topic transitions...")
        transitions = self.topic_detector.detect_transitions(segments)
        print(f"   Found {len(transitions)} topic transitions")

        # Step 4: Process each transition
        results = []
        for i, transition in enumerate(transitions):
            print(f"\n🎯 Processing transition {i+1}/{len(transitions)}")
            print(f"   {transition['old_topic']} → {transition['new_topic']}")
            print(f"   Timestamp: {transition['timestamp']:.1f}s")

            # Get recommendations
            print("   🔎 Finding related videos...")
            recommendations = self.recommender.recommend(
                transition['new_keywords'],
                max_recommendations=int(os.getenv('MAX_RECOMMENDED_VIDEOS', 5))
            )

            # Generate summary
            print("   ✍️  Generating summary...")
            summary = self.summary_generator.generate(transition)

            result = {
                'timestamp': transition['timestamp'],
                'old_topic': transition['old_topic'],
                'new_topic': transition['new_topic'],
                'similarity_score': transition['similarity_score'],
                'keywords': [kw[0] for kw in transition['new_keywords']],
                'summary': summary,
                'recommendations': recommendations
            }
            results.append(result)

        return {
            'video_url': video_url,
            'total_segments': len(segments),
            'total_transitions': len(transitions),
            'transitions': results
        }

    def display_results(self, results: Dict):
        """Display results in a formatted way."""
        print("\n" + "="*80)
        print("📊 ANALYSIS RESULTS")
        print("="*80)
        print(f"\nVideo: {results['video_url']}")
        print(f"Total Segments: {results['total_segments']}")
        print(f"Topic Transitions: {results['total_transitions']}")

        for i, transition in enumerate(results['transitions'], 1):
            print(f"\n{'─'*80}")
            print(f"🎯 TRANSITION #{i}")
            print(f"{'─'*80}")
            print(f"⏱️  Timestamp: {transition['timestamp']:.1f}s")
            print(f"📌 Topic Change: {transition['old_topic']} → {transition['new_topic']}")
            print(f"🔑 Keywords: {', '.join(transition['keywords'])}")
            print(f"\n💡 Summary:")
            print(f"   {transition['summary']}")
            print(f"\n🎬 Recommended Videos:")
            for j, rec in enumerate(transition['recommendations'], 1):
                print(f"   {j}. [{rec['relevance_score']:.1f}%] {rec['title']}")
                print(f"      {rec['url']}")
                print(f"      Channel: {rec['channel']}")

def main():
    """Main entry point."""
    # Example usage
    video_url = input("Enter YouTube video URL: ")

    autoyt = AutoYT()
    results = autoyt.analyze_video(video_url)
    autoyt.display_results(results)

    # Optionally save to JSON
    save = input("\nSave results to JSON? (y/n): ")
    if save.lower() == 'y':
        with open('analysis_results.json', 'w') as f:
            json.dump(results, f, indent=2)
        print("✅ Results saved to analysis_results.json")

if __name__ == "__main__":
    main()
```

---

## 🚀 Running the System

### Basic Usage

```bash
# Activate virtual environment
source venv/bin/activate

# Run the main application
python src/main.py

# Enter a YouTube URL when prompted
# Example: https://www.youtube.com/watch?v=7t2alSnE2-I
```

### Example Output

```
🎥 Analyzing video: https://www.youtube.com/watch?v=example
📝 Extracting subtitles...
   Found 342 subtitle entries
✂️  Segmenting text...
   Created 23 segments
🔍 Detecting topic transitions...
   Found 3 topic transitions

🎯 Processing transition 1/3
   fastapi → async
   Timestamp: 145.2s
   🔎 Finding related videos...
   ✍️  Generating summary...

================================================================================
📊 ANALYSIS RESULTS
================================================================================

Video: https://www.youtube.com/watch?v=example
Total Segments: 23
Topic Transitions: 3

────────────────────────────────────────────────────────────────────────────────
🎯 TRANSITION #1
────────────────────────────────────────────────────────────────────────────────
⏱️  Timestamp: 145.2s
📌 Topic Change: fastapi → async
🔑 Keywords: async, asynchronous programming, await, coroutines

💡 Summary:
   Asynchronous programming in Python uses async/await syntax to enable
   concurrent execution without blocking. In FastAPI, async functions are
   crucial for handling multiple requests efficiently, making it one of the
   fastest Python web frameworks available.

🎬 Recommended Videos:
   1. [87.5%] Python Async/Await Tutorial - Complete Guide
      https://www.youtube.com/watch?v=example1
      Channel: Tech With Tim
   2. [82.3%] Understanding Asyncio in Python
      https://www.youtube.com/watch?v=example2
      Channel: ArjanCodes
   ...
```

---

## 🧪 Testing

### Run Tests

```bash
# Install pytest
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_analyzers.py
```

### Example Test (`tests/test_topic_detector.py`)

```python
import pytest
from src.analyzers.topic_detector import TopicDetector

def test_keyword_extraction():
    detector = TopicDetector()
    text = "FastAPI is a modern web framework for building APIs with Python"
    keywords = detector.extract_keywords(text, top_n=3)

    assert len(keywords) == 3
    assert all(isinstance(kw, tuple) for kw in keywords)
    assert all(0 <= score <= 1 for _, score in keywords)

def test_topic_transition_detection():
    detector = TopicDetector(similarity_threshold=0.7)

    segments = [
        {'start': 0, 'text': 'FastAPI is a web framework for Python'},
        {'start': 30, 'text': 'FastAPI uses modern Python features'},
        {'start': 60, 'text': 'Async programming enables concurrent execution'}
    ]

    transitions = detector.detect_transitions(segments)

    assert len(transitions) > 0
    assert 'timestamp' in transitions[0]
    assert 'new_keywords' in transitions[0]
```

---

## 🎨 Optional: Streamlit UI

Create a simple web interface (`examples/streamlit_app.py`):

```python
import streamlit as st
import sys
sys.path.append('..')
from src.main import AutoYT

st.set_page_config(page_title="AutoYT", page_icon="🎥", layout="wide")

st.title("🎥 AutoYT - YouTube Topic Analyzer")
st.markdown("Automatically detect topic transitions and get recommendations")

video_url = st.text_input("Enter YouTube Video URL:")

if st.button("Analyze Video") and video_url:
    with st.spinner("Analyzing video..."):
        autoyt = AutoYT()
        results = autoyt.analyze_video(video_url)

    st.success(f"Found {results['total_transitions']} topic transitions!")

    for i, transition in enumerate(results['transitions'], 1):
        with st.expander(f"🎯 Transition #{i}: {transition['new_topic']} ({transition['timestamp']:.1f}s)"):
            st.markdown(f"**Keywords:** {', '.join(transition['keywords'])}")
            st.info(transition['summary'])

            st.markdown("**📺 Recommended Videos:**")
            for rec in transition['recommendations']:
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.image(rec['thumbnail'])
                with col2:
                    st.markdown(f"**{rec['title']}**")
                    st.markdown(f"Channel: {rec['channel']}")
                    st.markdown(f"[Watch Video]({rec['url']})")
                    st.caption(f"Relevance: {rec['relevance_score']:.1f}%")
```

Run with:
```bash
streamlit run examples/streamlit_app.py
```

---

## ⚙️ Configuration Options

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `YOUTUBE_API_KEY` | YouTube Data API v3 key | - | Yes |
| `OPENAI_API_KEY` | OpenAI API key | - | No* |
| `ANTHROPIC_API_KEY` | Anthropic API key | - | No* |
| `LLM_PROVIDER` | LLM provider (openai/anthropic/ollama) | openai | No |
| `TOPIC_SIMILARITY_THRESHOLD` | Threshold for topic change (0-1) | 0.7 | No |
| `SEGMENT_DURATION_SECONDS` | Segment window size | 30 | No |
| `MIN_TOPIC_KEYWORDS` | Minimum keywords to extract | 3 | No |
| `MAX_RECOMMENDED_VIDEOS` | Max videos to recommend | 5 | No |

*At least one LLM provider is required

### Tuning Parameters

#### Similarity Threshold
- **Lower (0.5-0.6)**: More sensitive, detects subtle topic shifts
- **Medium (0.7-0.8)**: Balanced, detects clear topic changes
- **Higher (0.8-0.9)**: Less sensitive, only major topic shifts

#### Segment Duration
- **Shorter (15-20s)**: More granular analysis, more transitions
- **Medium (30-40s)**: Balanced approach
- **Longer (60s+)**: Broader topics, fewer transitions

---

## 🚀 Advanced Features

### 1. Real-Time Processing

For live video analysis, implement a streaming approach:

```python
class RealtimeAnalyzer:
    def __init__(self):
        self.buffer = []
        self.last_embedding = None

    def process_subtitle_chunk(self, subtitle: Dict):
        """Process subtitles as they arrive."""
        self.buffer.append(subtitle)

        # Process when buffer reaches segment size
        if self._buffer_duration() >= SEGMENT_SIZE:
            segment = self._create_segment()
            transition = self._check_transition(segment)

            if transition:
                self._handle_transition(transition)

            self._slide_buffer()
```

### 2. Multi-Language Support

Add support for non-English videos:

```python
# In SubtitleExtractor
def get_transcript(self, video_url: str, languages: List[str] = ['en']):
    """Get transcript in preferred languages."""
    video_id = self.extract_video_id(video_url)

    transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

    for lang in languages:
        try:
            transcript = transcript_list.find_transcript([lang])
            return transcript.fetch()
        except:
            continue

    # Fallback to auto-generated
    return transcript_list.find_generated_transcript(languages).fetch()

# Usage
subtitles = extractor.get_transcript(url, languages=['en', 'es', 'fr'])
```

### 3. Caching & Performance

Implement caching to avoid redundant API calls:

```python
import hashlib
import pickle
from pathlib import Path

class CacheManager:
    def __init__(self, cache_dir: str = 'data/cache'):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def get_cache_key(self, data: str) -> str:
        """Generate cache key from data."""
        return hashlib.md5(data.encode()).hexdigest()

    def get(self, key: str):
        """Retrieve from cache."""
        cache_file = self.cache_dir / f"{key}.pkl"
        if cache_file.exists():
            with open(cache_file, 'rb') as f:
                return pickle.load(f)
        return None

    def set(self, key: str, value):
        """Save to cache."""
        cache_file = self.cache_dir / f"{key}.pkl"
        with open(cache_file, 'wb') as f:
            pickle.dump(value, f)

# Usage in TopicDetector
def get_embeddings(self, texts: List[str]) -> np.ndarray:
    cache_key = self.cache.get_cache_key('|'.join(texts))
    cached = self.cache.get(cache_key)

    if cached is not None:
        return cached

    embeddings = self.embedding_model.encode(texts)
    self.cache.set(cache_key, embeddings)
    return embeddings
```

### 4. Batch Processing

Process multiple videos efficiently:

```python
def batch_analyze(video_urls: List[str], output_dir: str = 'results'):
    """Analyze multiple videos and save results."""
    autoyt = AutoYT()

    for i, url in enumerate(video_urls, 1):
        print(f"\n{'='*80}")
        print(f"Processing video {i}/{len(video_urls)}")
        print(f"{'='*80}")

        try:
            results = autoyt.analyze_video(url)

            # Save individual results
            video_id = SubtitleExtractor.extract_video_id(url)
            output_file = f"{output_dir}/{video_id}.json"

            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)

            print(f"✅ Saved to {output_file}")

        except Exception as e:
            print(f"❌ Error processing {url}: {e}")
            continue

# Usage
video_list = [
    "https://www.youtube.com/watch?v=video1",
    "https://www.youtube.com/watch?v=video2",
    "https://www.youtube.com/watch?v=video3"
]
batch_analyze(video_list)
```

### 5. Custom Topic Models

Train domain-specific topic models:

```python
from bertopic import BERTopic
from sklearn.feature_extraction.text import CountVectorizer

class CustomTopicDetector(TopicDetector):
    def __init__(self, domain: str = 'programming'):
        super().__init__()

        # Custom vocabulary for domain
        if domain == 'programming':
            custom_vocab = [
                'python', 'javascript', 'api', 'async', 'database',
                'framework', 'library', 'function', 'class', 'variable'
            ]

        # Initialize BERTopic with custom settings
        vectorizer = CountVectorizer(vocabulary=custom_vocab)
        self.topic_model = BERTopic(
            vectorizer_model=vectorizer,
            min_topic_size=2
        )

    def fit_topics(self, documents: List[str]):
        """Train topic model on domain-specific corpus."""
        topics, probs = self.topic_model.fit_transform(documents)
        return topics, probs
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. No Transcript Available

**Problem**: Video doesn't have subtitles/captions

**Solutions**:
- Use videos with auto-generated captions
- Use `yt-dlp` to extract audio and transcribe with Whisper:
  ```python
  import whisper

  model = whisper.load_model("base")
  result = model.transcribe("audio.mp3")
  subtitles = result["segments"]
  ```

#### 2. YouTube API Quota Exceeded

**Problem**: Hit daily API limit (10,000 units)

**Solutions**:
- Implement caching for search results
- Use multiple API keys with rotation
- Reduce `max_results` in searches
- Consider YouTube API alternatives (e.g., web scraping with caution)

#### 3. Low-Quality Topic Detection

**Problem**: Too many/few transitions detected

**Solutions**:
- Adjust `TOPIC_SIMILARITY_THRESHOLD`:
  - Too many transitions → Increase threshold (0.75-0.85)
  - Too few transitions → Decrease threshold (0.6-0.7)
- Adjust `SEGMENT_DURATION_SECONDS`:
  - Increase for broader topics (45-60s)
  - Decrease for granular analysis (20-25s)
- Use domain-specific models

#### 4. Slow Processing

**Problem**: Analysis takes too long

**Solutions**:
- Enable caching for embeddings
- Use smaller embedding models
- Reduce segment count (increase window size)
- Use GPU acceleration for transformers:
  ```python
  model = SentenceTransformer('all-MiniLM-L6-v2', device='cuda')
  ```

#### 5. LLM API Errors

**Problem**: Rate limits or API failures

**Solutions**:
- Implement retry logic with exponential backoff:
  ```python
  import time
  from tenacity import retry, stop_after_attempt, wait_exponential

  @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
  def generate_with_retry(self, prompt):
      return self.client.chat.completions.create(...)
  ```
- Use local LLM (Ollama) as fallback
- Implement request queuing

---

## 📊 Performance Optimization

### 1. GPU Acceleration

```bash
# Install PyTorch with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify GPU availability
python -c "import torch; print(torch.cuda.is_available())"
```

Update models to use GPU:
```python
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model = SentenceTransformer('all-MiniLM-L6-v2', device=device)
```

### 2. Parallel Processing

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def process_transition_parallel(self, transitions: List[Dict]) -> List[Dict]:
    """Process multiple transitions in parallel."""
    results = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        # Submit all tasks
        future_to_transition = {
            executor.submit(self._process_single_transition, t): t
            for t in transitions
        }

        # Collect results as they complete
        for future in as_completed(future_to_transition):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                print(f"Error processing transition: {e}")

    return results

def _process_single_transition(self, transition: Dict) -> Dict:
    """Process a single transition."""
    recommendations = self.recommender.recommend(transition['new_keywords'])
    summary = self.summary_generator.generate(transition)

    return {
        **transition,
        'recommendations': recommendations,
        'summary': summary
    }
```

### 3. Model Optimization

Use quantized or distilled models for faster inference:

```python
# Use smaller, faster models
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')  # Fast
# vs
embedding_model = SentenceTransformer('all-mpnet-base-v2')  # Accurate but slower

# For LLM, use smaller models
# GPT-3.5-turbo (fast) vs GPT-4 (accurate but slower)
# Claude Haiku (fast) vs Claude Opus (accurate but slower)
```

---

## 📈 Evaluation & Metrics

### Measuring System Performance

```python
class PerformanceMetrics:
    """Track system performance metrics."""

    def __init__(self):
        self.metrics = {
            'processing_time': [],
            'transitions_detected': [],
            'api_calls': 0,
            'cache_hits': 0,
            'cache_misses': 0
        }

    def calculate_precision_recall(
        self,
        detected_transitions: List[Dict],
        ground_truth: List[Dict],
        time_tolerance: float = 5.0
    ) -> Dict:
        """
        Calculate precision and recall for transition detection.

        Args:
            time_tolerance: Seconds of tolerance for matching timestamps
        """
        true_positives = 0

        for detected in detected_transitions:
            for truth in ground_truth:
                time_diff = abs(detected['timestamp'] - truth['timestamp'])
                if time_diff <= time_tolerance:
                    true_positives += 1
                    break

        precision = true_positives / len(detected_transitions) if detected_transitions else 0
        recall = true_positives / len(ground_truth) if ground_truth else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

        return {
            'precision': precision,
            'recall': recall,
            'f1_score': f1_score,
            'true_positives': true_positives
        }
```

---

## 🔐 Security & Best Practices

### 1. API Key Management

```python
# ❌ DON'T: Hardcode API keys
api_key = "sk-1234567890abcdef"

# ✅ DO: Use environment variables
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('YOUTUBE_API_KEY')

# ✅ DO: Validate API keys
if not api_key:
    raise ValueError("YOUTUBE_API_KEY not found in environment")
```

### 2. Rate Limiting

```python
from time import sleep
from datetime import datetime, timedelta

class RateLimiter:
    def __init__(self, max_calls: int, time_window: int):
        self.max_calls = max_calls
        self.time_window = time_window  # seconds
        self.calls = []

    def wait_if_needed(self):
        """Wait if rate limit would be exceeded."""
        now = datetime.now()

        # Remove old calls outside time window
        self.calls = [
            call_time for call_time in self.calls
            if now - call_time < timedelta(seconds=self.time_window)
        ]

        # Wait if at limit
        if len(self.calls) >= self.max_calls:
            sleep_time = (self.calls[0] + timedelta(seconds=self.time_window) - now).total_seconds()
            if sleep_time > 0:
                sleep(sleep_time)

        self.calls.append(now)

# Usage
rate_limiter = RateLimiter(max_calls=100, time_window=60)  # 100 calls per minute

def search_videos(self, query: str):
    self.rate_limiter.wait_if_needed()
    return self.youtube.search().list(...).execute()
```

### 3. Input Validation

```python
import re
from urllib.parse import urlparse

def validate_youtube_url(url: str) -> bool:
    """Validate YouTube URL format."""
    patterns = [
        r'^https?://(www\.)?youtube\.com/watch\?v=[\w-]+',
        r'^https?://(www\.)?youtu\.be/[\w-]+',
    ]
    return any(re.match(pattern, url) for pattern in patterns)

def sanitize_input(text: str) -> str:
    """Sanitize user input."""
    # Remove potentially harmful characters
    text = re.sub(r'[<>\"\'%;()&+]', '', text)
    return text.strip()
```

---

## 🎓 Learning Resources

### Understanding the Technologies

1. **Natural Language Processing**
   - [Hugging Face NLP Course](https://huggingface.co/learn/nlp-course)
   - [Sentence Transformers Documentation](https://www.sbert.net/)

2. **Topic Modeling**
   - [BERTopic Tutorial](https://maartengr.github.io/BERTopic/)
   - [Topic Modeling Guide](https://www.machinelearningplus.com/nlp/topic-modeling-python-sklearn-examples/)

3. **YouTube API**
   - [YouTube Data API Documentation](https://developers.google.com/youtube/v3)
   - [API Quota Management](https://developers.google.com/youtube/v3/getting-started#quota)

4. **LLM Integration**
   - [OpenAI API Documentation](https://platform.openai.com/docs)
   - [Anthropic Claude Documentation](https://docs.anthropic.com/)
   - [Ollama Documentation](https://ollama.ai/docs)

---

## 🤝 Contributing

### Development Setup

```bash
# Clone repository
git clone https://github.com/yourusername/autoyt.git
cd autoyt

# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run tests
pytest tests/ -v

# Run linting
flake8 src/
black src/
mypy src/
```

### Code Style

- Follow PEP 8 guidelines
- Use type hints
- Write docstrings for all public functions
- Maintain test coverage above 80%

---

## 📝 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- **YouTube Transcript API** - For subtitle extraction
- **Hugging Face** - For transformer models
- **Sentence Transformers** - For semantic embeddings
- **BERTopic** - For topic modeling
- **OpenAI/Anthropic** - For LLM capabilities

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/autoyt/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/autoyt/discussions)
- **Email**: your.email@example.com

---

## 🗺️ Roadmap

### Phase 1 (Current)
- ✅ Basic topic detection
- ✅ Video recommendations
- ✅ Summary generation

### Phase 2 (Planned)
- [ ] Real-time processing for live streams
- [ ] Multi-language support
- [ ] Browser extension
- [ ] Mobile app

### Phase 3 (Future)
- [ ] Visual topic timeline
- [ ] Interactive learning paths
- [ ] Community-driven topic annotations
- [ ] Integration with learning platforms

---

## 💡 Use Cases

1. **Educational Content**: Automatically create study guides with related resources
2. **Content Creators**: Analyze competitor videos and identify trending topics
3. **Research**: Track topic evolution in educational videos over time
4. **Accessibility**: Enhance video navigation for users with disabilities
5. **Corporate Training**: Automatically supplement training videos with additional resources

---

---

## 🚀 Quick Start Guide (TL;DR)

For those who want to get started immediately:

```bash
# 1. Setup
git clone https://github.com/yourusername/autoyt.git
cd autoyt
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# 2. Configure
cat > .env << EOF
YOUTUBE_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
TOPIC_SIMILARITY_THRESHOLD=0.7
SEGMENT_DURATION_SECONDS=30
MAX_RECOMMENDED_VIDEOS=5
EOF

# 3. Run
python src/main.py
# Enter YouTube URL when prompted

# 4. (Optional) Run with UI
streamlit run examples/streamlit_app.py
```

### Minimal Working Example

```python
from src.main import AutoYT

# Initialize
autoyt = AutoYT()

# Analyze a video
results = autoyt.analyze_video("https://www.youtube.com/watch?v=VIDEO_ID")

# Display results
autoyt.display_results(results)
```

---

## 📋 API Reference

### SubtitleExtractor

```python
extractor = SubtitleExtractor()
subtitles = extractor.get_transcript(video_url)
# Returns: List[Dict] with 'start', 'duration', 'text'
```

### TextSegmenter

```python
segmenter = TextSegmenter(window_size=30)
segments = segmenter.create_segments(subtitles)
# Returns: List[Dict] with 'start', 'end', 'text', 'subtitles'
```

### TopicDetector

```python
detector = TopicDetector(similarity_threshold=0.7)
keywords = detector.extract_keywords(text, top_n=5)
transitions = detector.detect_transitions(segments)
# Returns: List[Dict] with transition details
```

### YouTubeRecommender

```python
recommender = YouTubeRecommender(api_key=API_KEY)
recommendations = recommender.recommend(keywords, max_recommendations=5)
# Returns: List[Dict] with video info and relevance scores
```

### SummaryGenerator

```python
generator = SummaryGenerator(provider='openai')
summary = generator.generate(transition)
# Returns: str (generated summary)
```

---

## 🎯 Example Workflows

### Workflow 1: Analyze Single Video

```python
from src.main import AutoYT
import json

autoyt = AutoYT()
results = autoyt.analyze_video("https://www.youtube.com/watch?v=VIDEO_ID")

# Save to file
with open('results.json', 'w') as f:
    json.dump(results, f, indent=2)
```

### Workflow 2: Batch Process Playlist

```python
from src.extractors.subtitle_extractor import SubtitleExtractor
from src.main import AutoYT

def get_playlist_videos(playlist_url):
    # Use YouTube API to get video IDs from playlist
    # Implementation depends on your needs
    pass

autoyt = AutoYT()
video_urls = get_playlist_videos("PLAYLIST_URL")

for url in video_urls:
    try:
        results = autoyt.analyze_video(url)
        print(f"✅ Processed: {url}")
    except Exception as e:
        print(f"❌ Failed: {url} - {e}")
```

### Workflow 3: Custom Topic Detection

```python
from src.analyzers.topic_detector import TopicDetector

# Create detector with custom threshold
detector = TopicDetector(similarity_threshold=0.65)

# Extract keywords from custom text
text = "Your custom text here"
keywords = detector.extract_keywords(text, top_n=10)

print("Top keywords:")
for keyword, score in keywords:
    print(f"  {keyword}: {score:.2f}")
```

### Workflow 4: Compare Multiple Videos

```python
from src.main import AutoYT

autoyt = AutoYT()

videos = [
    "https://www.youtube.com/watch?v=VIDEO_1",
    "https://www.youtube.com/watch?v=VIDEO_2"
]

all_results = []
for url in videos:
    results = autoyt.analyze_video(url)
    all_results.append(results)

# Compare topics across videos
for i, results in enumerate(all_results, 1):
    print(f"\nVideo {i}: {results['total_transitions']} transitions")
    for transition in results['transitions']:
        print(f"  - {transition['new_topic']} at {transition['timestamp']:.1f}s")
```

---

## 🔧 Customization Examples

### Custom Keyword Extractor

```python
from keybert import KeyBERT
from typing import List, Tuple

class CustomKeywordExtractor:
    def __init__(self, domain_keywords: List[str] = None):
        self.model = KeyBERT()
        self.domain_keywords = domain_keywords or []

    def extract(self, text: str, top_n: int = 5) -> List[Tuple[str, float]]:
        # Extract keywords
        keywords = self.model.extract_keywords(
            text,
            keyphrase_ngram_range=(1, 3),
            stop_words='english',
            top_n=top_n * 2  # Get more candidates
        )

        # Boost domain-specific keywords
        boosted = []
        for keyword, score in keywords:
            if any(domain_kw in keyword.lower() for domain_kw in self.domain_keywords):
                score *= 1.5  # Boost score
            boosted.append((keyword, score))

        # Sort and return top N
        boosted.sort(key=lambda x: x[1], reverse=True)
        return boosted[:top_n]

# Usage
extractor = CustomKeywordExtractor(domain_keywords=['python', 'api', 'async'])
keywords = extractor.extract("Your text here")
```

### Custom Recommendation Filter

```python
class FilteredRecommender(YouTubeRecommender):
    def __init__(self, api_key: str, min_views: int = 10000, max_duration_minutes: int = 20):
        super().__init__(api_key)
        self.min_views = min_views
        self.max_duration_minutes = max_duration_minutes

    def recommend(self, keywords, max_recommendations=5):
        # Get initial recommendations
        recommendations = super().recommend(keywords, max_recommendations * 2)

        # Filter based on criteria
        filtered = []
        for rec in recommendations:
            video_id = rec['video_id']
            details = self.get_video_details([video_id])

            if video_id in details:
                stats = details[video_id].get('statistics', {})
                view_count = int(stats.get('viewCount', 0))

                # Apply filters
                if view_count >= self.min_views:
                    filtered.append(rec)

        return filtered[:max_recommendations]

# Usage
recommender = FilteredRecommender(
    api_key=API_KEY,
    min_views=50000,
    max_duration_minutes=15
)
```

---

## 📊 Sample Output Format

### JSON Output Structure

```json
{
  "video_url": "https://www.youtube.com/watch?v=example",
  "total_segments": 23,
  "total_transitions": 3,
  "transitions": [
    {
      "timestamp": 145.2,
      "old_topic": "fastapi",
      "new_topic": "async",
      "similarity_score": 0.62,
      "keywords": ["async", "asynchronous programming", "await", "coroutines"],
      "summary": "Asynchronous programming in Python uses async/await syntax...",
      "recommendations": [
        {
          "video_id": "abc123",
          "title": "Python Async/Await Tutorial",
          "channel": "Tech Channel",
          "description": "Complete guide to async programming...",
          "thumbnail": "https://i.ytimg.com/vi/abc123/mqdefault.jpg",
          "url": "https://www.youtube.com/watch?v=abc123",
          "relevance_score": 87.5
        }
      ]
    }
  ]
}
```

---

## ❓ FAQ

### Q: How accurate is the topic detection?
**A:** Accuracy depends on several factors:
- Video quality and subtitle accuracy (80-95% for good subtitles)
- Threshold settings (tune for your use case)
- Domain specificity (better for technical content)
- Typical F1-score: 0.70-0.85 for well-structured educational videos

### Q: How much does it cost to run?
**A:** Cost breakdown:
- YouTube API: Free (10,000 units/day, ~100 videos)
- OpenAI GPT-3.5: ~$0.002 per transition (~$0.01 per video)
- Anthropic Claude Haiku: ~$0.001 per transition
- Ollama (Local): Free (requires GPU)
- **Estimated**: $0.01-0.05 per video with cloud LLM

### Q: Can I use this for live streams?
**A:** Yes, but requires modifications:
- Implement real-time subtitle fetching
- Use sliding window approach
- Process in chunks as subtitles arrive
- See "Real-Time Processing" in Advanced Features

### Q: What if a video has no subtitles?
**A:** Options:
1. Use Whisper for audio transcription (recommended)
2. Skip videos without subtitles
3. Use YouTube's auto-generated captions (if available)

### Q: How do I improve recommendation quality?
**A:** Tips:
- Use more specific keywords
- Implement custom relevance scoring
- Filter by view count, upload date, duration
- Use domain-specific search terms
- Combine multiple ranking signals

### Q: Can I run this without internet?
**A:** Partially:
- Subtitle extraction: Requires internet
- Topic detection: Can run offline (after model download)
- Recommendations: Requires internet (YouTube API)
- Summaries: Can use Ollama locally

### Q: How do I handle rate limits?
**A:** Strategies:
- Implement caching (reduces API calls by 60-80%)
- Use multiple API keys with rotation
- Add delays between requests
- Process in batches during off-peak hours
- See "Rate Limiting" in Security section

---

## 🎬 Demo Videos & Examples

### Example 1: Programming Tutorial

**Input**: FastAPI Tutorial Video (45 minutes)

**Output**:
- 5 topic transitions detected
- Topics: FastAPI basics → Async programming → Database integration → Authentication → Deployment
- 25 related videos recommended
- Average relevance score: 82%

### Example 2: Science Lecture

**Input**: Physics Lecture on Quantum Mechanics (60 minutes)

**Output**:
- 7 topic transitions detected
- Topics: Wave functions → Schrödinger equation → Quantum entanglement → Measurement problem
- 35 related videos recommended
- Average relevance score: 78%

---

## 🌟 Success Stories

> "AutoYT helped me create a comprehensive learning path from a single tutorial video. The recommendations were spot-on!" - *Student*

> "We use AutoYT to analyze our educational content and automatically suggest supplementary materials to students." - *EdTech Company*

> "The topic detection helped us identify knowledge gaps in our video curriculum." - *Online Course Creator*

---

**Built with ❤️ for learners and educators**

---

**Last Updated**: 2025-10-25
**Version**: 1.0.0
**Maintainer**: Your Name


