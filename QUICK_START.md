# AutoYT - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.9+
- YouTube Data API Key ([Get it here](https://console.cloud.google.com/apis/credentials))
- OpenAI API Key ([Get it here](https://platform.openai.com/api-keys)) OR use Ollama locally

### Installation

```bash
# 1. Create project directory
mkdir autoyt && cd autoyt

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Create requirements.txt
cat > requirements.txt << 'EOF'
youtube-transcript-api==0.6.1
google-api-python-client==2.108.0
sentence-transformers==2.2.2
keybert==0.8.3
scikit-learn==1.3.2
openai==1.3.7
python-dotenv==1.0.0
numpy==1.26.2
EOF

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create .env file
cat > .env << 'EOF'
YOUTUBE_API_KEY=your_youtube_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
TOPIC_SIMILARITY_THRESHOLD=0.7
SEGMENT_DURATION_SECONDS=30
MAX_RECOMMENDED_VIDEOS=5
LLM_PROVIDER=openai
EOF
```

### Create Project Structure

```bash
mkdir -p src/{extractors,processors,analyzers,recommenders,generators,utils}
touch src/__init__.py
touch src/{extractors,processors,analyzers,recommenders,generators,utils}/__init__.py
```

### Minimal Working Example

Create `test_autoyt.py`:

```python
from youtube_transcript_api import YouTubeTranscriptApi
from sentence_transformers import SentenceTransformer
from keybert import KeyBERT
from sklearn.metrics.pairwise import cosine_similarity
from googleapiclient.discovery import build
from openai import OpenAI
import os
from dotenv import load_dotenv
import re

load_dotenv()

# Extract video ID
def extract_video_id(url):
    match = re.search(r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)', url)
    return match.group(1) if match else None

# Get subtitles
def get_subtitles(video_url):
    video_id = extract_video_id(video_url)
    return YouTubeTranscriptApi.get_transcript(video_id)

# Create segments
def create_segments(subtitles, window_size=30):
    segments = []
    current = {'start': 0, 'end': window_size, 'text': ''}
    
    for sub in subtitles:
        if sub['start'] < current['end']:
            current['text'] += ' ' + sub['text']
        else:
            segments.append(current)
            current = {'start': current['end'], 'end': current['end'] + window_size, 'text': sub['text']}
    
    if current['text']:
        segments.append(current)
    return segments

# Detect transitions
def detect_transitions(segments, threshold=0.7):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    kw_model = KeyBERT()
    
    texts = [seg['text'] for seg in segments]
    embeddings = model.encode(texts)
    
    transitions = []
    for i in range(1, len(segments)):
        similarity = cosine_similarity(
            embeddings[i-1].reshape(1, -1),
            embeddings[i].reshape(1, -1)
        )[0][0]
        
        if similarity < threshold:
            keywords = kw_model.extract_keywords(segments[i]['text'], top_n=3)
            transitions.append({
                'timestamp': segments[i]['start'],
                'keywords': [kw[0] for kw in keywords],
                'text': segments[i]['text'][:200]
            })
    
    return transitions

# Get recommendations
def get_recommendations(keywords):
    youtube = build('youtube', 'v3', developerKey=os.getenv('YOUTUBE_API_KEY'))
    query = ' '.join(keywords[:2])
    
    request = youtube.search().list(
        part='snippet',
        q=query,
        type='video',
        maxResults=3
    )
    response = request.execute()
    
    return [{
        'title': item['snippet']['title'],
        'url': f"https://www.youtube.com/watch?v={item['id']['videoId']}"
    } for item in response.get('items', [])]

# Generate summary
def generate_summary(transition):
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    prompt = f"""Explain what "{transition['keywords'][0]}" means in 2 sentences.
Context: {transition['text']}"""
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100
    )
    return response.choices[0].message.content

# Main function
def analyze_video(video_url):
    print(f"🎥 Analyzing: {video_url}\n")
    
    # Extract and process
    subtitles = get_subtitles(video_url)
    segments = create_segments(subtitles)
    transitions = detect_transitions(segments)
    
    print(f"Found {len(transitions)} topic transitions\n")
    
    # Process each transition
    for i, transition in enumerate(transitions, 1):
        print(f"{'='*60}")
        print(f"🎯 TRANSITION #{i}")
        print(f"{'='*60}")
        print(f"⏱️  Timestamp: {transition['timestamp']:.1f}s")
        print(f"🔑 Keywords: {', '.join(transition['keywords'])}")
        
        # Get recommendations
        print("\n🎬 Recommended Videos:")
        recommendations = get_recommendations(transition['keywords'])
        for j, rec in enumerate(recommendations, 1):
            print(f"  {j}. {rec['title']}")
            print(f"     {rec['url']}")
        
        # Generate summary
        print("\n💡 Summary:")
        summary = generate_summary(transition)
        print(f"  {summary}\n")

if __name__ == "__main__":
    # Example: Replace with your video URL
    video_url = input("Enter YouTube URL: ")
    analyze_video(video_url)
```

### Run It!

```bash
python test_autoyt.py
```

Enter a YouTube URL when prompted (e.g., a programming tutorial).

## 📊 What Happens Next?

1. **Subtitle Extraction**: Downloads video subtitles with timestamps
2. **Segmentation**: Divides content into 30-second chunks
3. **Topic Detection**: Analyzes semantic similarity between segments
4. **Transition Detection**: Identifies when topics change significantly
5. **Recommendations**: Searches YouTube for related videos
6. **Summary Generation**: Creates contextual explanations using AI

## 🎯 Expected Output

```
🎥 Analyzing: https://www.youtube.com/watch?v=example

Found 3 topic transitions

============================================================
🎯 TRANSITION #1
============================================================
⏱️  Timestamp: 145.2s
🔑 Keywords: async, asynchronous, await

🎬 Recommended Videos:
  1. Python Async/Await Tutorial
     https://www.youtube.com/watch?v=...
  2. Understanding Asyncio
     https://www.youtube.com/watch?v=...

💡 Summary:
  Asynchronous programming allows Python to handle multiple tasks
  concurrently without blocking, using async/await syntax.
```

## 🔧 Troubleshooting

### "No transcript available"
- Try a different video with captions/subtitles
- Look for videos with the [CC] icon

### "API quota exceeded"
- YouTube API has daily limits (10,000 units)
- Wait 24 hours or use a different API key

### "Model download slow"
- First run downloads ML models (~500MB)
- Subsequent runs are much faster

### "OpenAI API error"
- Check your API key is correct
- Ensure you have credits in your account
- Alternative: Use Ollama locally (free)

## 🎓 Next Steps

1. **Read Full Documentation**: See `README.md` for complete details
2. **Customize Parameters**: Adjust threshold and window size
3. **Add Features**: Implement caching, batch processing, UI
4. **Optimize**: Use GPU acceleration, parallel processing

## 💡 Tips

- Start with educational/tutorial videos (better results)
- Adjust `TOPIC_SIMILARITY_THRESHOLD` if too many/few transitions
- Use shorter videos (10-30 min) for testing
- Cache results to avoid re-processing

## 📚 Resources

- Full README: `README.md`
- YouTube API Docs: https://developers.google.com/youtube/v3
- Sentence Transformers: https://www.sbert.net/
- OpenAI API: https://platform.openai.com/docs

---

**Ready to build the full system? Check out the complete README.md!**

