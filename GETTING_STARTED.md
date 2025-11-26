# Getting Started with AutoYT

## 🎉 Implementation Complete!

All source code has been successfully created. Follow these steps to get AutoYT running.

---

## ⚡ Quick Start (5 minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs all required packages:
- `python-dotenv` - Environment variables
- `youtube-transcript-api` - Subtitle extraction
- `sentence-transformers` - AI embeddings
- `keybert` - Keyword extraction
- `scikit-learn` - Similarity calculations
- `google-api-python-client` - YouTube API
- `openai` - OpenAI GPT (optional)
- `anthropic` - Anthropic Claude (optional)
- `ollama` - Local LLM (optional)

**Note**: First installation may take 5-10 minutes as it downloads AI models.

---

### Step 2: Get API Keys

#### Required: YouTube Data API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select existing)
3. Enable **YouTube Data API v3**
4. Go to **Credentials** → **Create Credentials** → **API Key**
5. Copy your API key

#### Optional: LLM API Key (for AI summaries)

Choose ONE of these options:

**Option A: OpenAI (Recommended)**
- Go to [OpenAI Platform](https://platform.openai.com/api-keys)
- Create an API key
- Cost: ~$0.002 per video analysis

**Option B: Anthropic Claude**
- Go to [Anthropic Console](https://console.anthropic.com/)
- Create an API key
- Cost: ~$0.001 per video analysis

**Option C: Ollama (Free, Local)**
- Install Ollama: [ollama.ai](https://ollama.ai)
- Run: `ollama pull llama3`
- No API key needed, runs on your computer

---

### Step 3: Configure Environment

```bash
# Copy the example file
cp .env.example .env

# Edit the file
nano .env  # or use your preferred editor
```

**Minimum configuration** (required):
```env
YOUTUBE_API_KEY=your_youtube_api_key_here
LLM_PROVIDER=ollama  # Use free local LLM
```

**Full configuration** (with OpenAI):
```env
YOUTUBE_API_KEY=your_youtube_api_key_here
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key_here
TOPIC_SIMILARITY_THRESHOLD=0.7
SEGMENT_DURATION_SECONDS=30
MAX_RECOMMENDED_VIDEOS=5
```

---

### Step 4: Verify Setup

```bash
python verify_setup.py
```

This checks:
- ✅ Python version (3.9+)
- ✅ All dependencies installed
- ✅ All files present
- ✅ .env file configured

Expected output:
```
✓ Setup Complete - Ready to Run!
```

---

### Step 5: Run AutoYT!

#### Option A: Interactive Mode
```bash
python src/main.py
```

Then enter a YouTube URL when prompted.

#### Option B: Examples Menu
```bash
python examples/basic_usage.py
```

Choose from 5 different usage examples.

---

## 📖 Usage Examples

### Example 1: Analyze a Single Video

```python
from src.main import AutoYT

# Initialize
autoyt = AutoYT()

# Analyze video
results = autoyt.analyze_video("https://www.youtube.com/watch?v=VIDEO_ID")

# Display results
autoyt.display_results(results)

# Save to JSON
autoyt.save_results(results, "output.json")
```

### Example 2: Custom Configuration

```python
from src.main import AutoYT
from src.config import config

# Adjust sensitivity
config.TOPIC_SIMILARITY_THRESHOLD = 0.65  # More sensitive
config.SEGMENT_DURATION_SECONDS = 45      # Longer segments

# Initialize with custom config
autoyt = AutoYT()

# Analyze
results = autoyt.analyze_video("https://www.youtube.com/watch?v=VIDEO_ID")
```

### Example 3: Process Specific Transitions

```python
from src.main import AutoYT

autoyt = AutoYT()
results = autoyt.analyze_video("https://www.youtube.com/watch?v=VIDEO_ID")

# Process each transition
for transition in results['transitions']:
    print(f"\n🎯 Topic: {transition['new_topic']}")
    print(f"⏱️  Time: {transition['timestamp']:.1f}s")
    print(f"💡 {transition['summary']}")
    
    # Show recommendations
    for rec in transition['recommendations']:
        print(f"   📺 {rec['title']}")
        print(f"      {rec['url']}")
```

---

## 🔧 Configuration Options

Edit `.env` to customize behavior:

| Variable | Default | Description |
|----------|---------|-------------|
| `YOUTUBE_API_KEY` | (required) | YouTube Data API v3 key |
| `LLM_PROVIDER` | `openai` | LLM provider: `openai`, `anthropic`, or `ollama` |
| `OPENAI_API_KEY` | - | OpenAI API key (if using OpenAI) |
| `ANTHROPIC_API_KEY` | - | Anthropic API key (if using Claude) |
| `TOPIC_SIMILARITY_THRESHOLD` | `0.7` | Topic change sensitivity (0-1, lower = more sensitive) |
| `SEGMENT_DURATION_SECONDS` | `30` | Time window for text segments |
| `MAX_RECOMMENDED_VIDEOS` | `5` | Number of recommendations per topic |
| `MIN_TOPIC_KEYWORDS` | `3` | Minimum keywords to extract |

---

## 🎯 What AutoYT Does

1. **Extracts Subtitles** - Downloads timestamped captions from YouTube
2. **Segments Text** - Divides subtitles into 30-second chunks
3. **Detects Topics** - Uses AI to identify when topics change
4. **Extracts Keywords** - Finds key terms for each topic
5. **Recommends Videos** - Searches YouTube for related content
6. **Generates Summaries** - Creates AI explanations of topic transitions

---

## 📊 Example Output

```
🎥 Analyzing video: https://www.youtube.com/watch?v=...
======================================================================

📝 Step 1/5: Extracting subtitles...
  ✓ Found 245 subtitle entries
  ✓ Video duration: ~612.5 seconds

✂️  Step 2/5: Segmenting text...
  ✓ Created 21 segments

🔍 Step 3/5: Detecting topic transitions...
  ✓ Transition detected at 180.0s (similarity: 0.623)
  ✓ Transition detected at 420.0s (similarity: 0.651)
  ✓ Found 2 topic transitions

🎬 Step 4/5: Finding related videos...
  Processing transition 1/2: async programming
    ✓ Found 5 recommendations

✍️  Step 5/5: Generating summaries...
  Generating summary 1/2...

======================================================================
✓ Analysis complete in 45.3 seconds!
======================================================================

📊 ANALYSIS RESULTS
======================================================================

🎯 TRANSITION #1
──────────────────────────────────────────────────────────────────────
⏱️  Timestamp: 180.0s
📌 Topic Change: fastapi → async programming
🔑 Keywords: async programming, concurrent code, await keywords

💡 Summary:
   Async programming is a programming paradigm that allows code to run
   concurrently without blocking. It's essential for FastAPI because it
   enables handling multiple HTTP requests simultaneously, making your
   API much faster and more efficient.

🎬 Recommended Videos:
   1. [87.5%] Python Async/Await Tutorial
      https://www.youtube.com/watch?v=...
      Channel: Tech With Tim
```

---

## 🐛 Troubleshooting

### "No module named 'dotenv'"
```bash
pip install -r requirements.txt
```

### "YouTube API quota exceeded"
- You've hit the daily limit (10,000 units)
- Wait 24 hours or create a new API key
- Each video analysis uses ~100 units

### "No transcripts available"
- The video doesn't have captions enabled
- Try a different video with subtitles

### "Ollama connection failed"
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama
ollama serve

# Pull model
ollama pull llama3
```

### "No topic transitions detected"
- Lower the threshold in `.env`:
  ```env
  TOPIC_SIMILARITY_THRESHOLD=0.6
  ```
- Try a video with more diverse topics

---

## 📚 Documentation

- **START_HERE.md** - Navigation guide
- **QUICK_START.md** - 5-minute setup
- **README.md** - Complete documentation (65 KB)
- **IMPLEMENTATION_STATUS.md** - Implementation details
- **PROJECT_SUMMARY.md** - High-level overview

---

## 🎓 Learning Path

1. **Beginners**: Start with `examples/basic_usage.py`
2. **Intermediate**: Read `QUICK_START.md` and customize config
3. **Advanced**: Read `README.md` for full API documentation

---

## 💡 Tips

- **First run is slow**: AI models need to download (~500 MB)
- **Use Ollama for free**: No API costs, runs locally
- **Adjust threshold**: Lower = more transitions detected
- **Longer segments**: Better for slow-paced videos
- **Batch processing**: Process multiple videos overnight

---

## 🚀 Next Steps

1. ✅ Install dependencies
2. ✅ Get API keys
3. ✅ Configure .env
4. ✅ Run verify_setup.py
5. ✅ Try your first video!

---

## 📞 Need Help?

1. Check `README.md` troubleshooting section
2. Run `python verify_setup.py` to diagnose issues
3. Review example code in `examples/basic_usage.py`
4. Check configuration in `.env`

---

**Ready to start? Run:**
```bash
python src/main.py
```

**Happy analyzing! 🎉**

