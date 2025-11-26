# AutoYT Installation Guide

## ⚠️ Prerequisites Required

Your system needs `pip` (Python package manager) installed first.

---

## 🔧 Step 1: Install pip

Run this command to install pip:

```bash
sudo apt update
sudo apt install python3-pip -y
```

**Time**: ~2 minutes  
**Size**: ~50 MB

After installation, verify pip is working:
```bash
pip3 --version
```

You should see something like: `pip 22.0.2 from /usr/lib/python3/dist-packages/pip (python 3.12)`

---

## 📦 Step 2: Install AutoYT Dependencies

Once pip is installed, run:

```bash
pip3 install -r requirements.txt
```

**OR** install packages individually:

```bash
pip3 install python-dotenv youtube-transcript-api sentence-transformers keybert scikit-learn google-api-python-client openai anthropic requests
```

**Time**: 5-10 minutes  
**Size**: ~500 MB (includes PyTorch for AI models)

---

## 🔑 Step 3: Get YouTube API Key

1. Go to: https://console.cloud.google.com/apis/credentials
2. Click "Create Project" (if you don't have one)
3. Enable "YouTube Data API v3":
   - Go to "Library"
   - Search for "YouTube Data API v3"
   - Click "Enable"
4. Create credentials:
   - Click "Create Credentials" → "API Key"
   - Copy the API key

**Time**: 2-3 minutes  
**Cost**: FREE (10,000 requests/day)

---

## ⚙️ Step 4: Configure Environment

Create your `.env` file:

```bash
cp .env.example .env
nano .env
```

Add your YouTube API key:

```
YOUTUBE_API_KEY=your_actual_api_key_here
LLM_PROVIDER=ollama
```

**LLM Options**:
- `ollama` - Free, local (recommended to start)
- `openai` - Paid, best quality (requires OPENAI_API_KEY)
- `anthropic` - Paid, good quality (requires ANTHROPIC_API_KEY)

---

## 🦙 Step 5: Install Ollama (Optional but Recommended)

For FREE AI summaries, install Ollama:

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Download Llama 3 model
ollama pull llama3
```

**Time**: 5-10 minutes  
**Size**: ~4.7 GB  
**Cost**: FREE

---

## ✅ Step 6: Verify Installation

Run the verification script:

```bash
python3 verify_setup.py
```

This will check:
- ✅ Python version (3.9+)
- ✅ All dependencies installed
- ✅ .env file exists
- ✅ API keys configured
- ✅ File structure correct

---

## 🚀 Step 7: Run Your First Analysis

Try the example:

```bash
python3 examples/basic_usage.py
```

Or analyze a specific video:

```bash
python3 src/main.py
```

---

## 📋 Quick Installation Script

Copy and paste this entire block:

```bash
# Install pip
sudo apt update && sudo apt install python3-pip -y

# Install AutoYT dependencies
pip3 install python-dotenv youtube-transcript-api sentence-transformers keybert scikit-learn google-api-python-client openai anthropic requests

# Install Ollama (optional, for free AI summaries)
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama3

# Configure environment
cp .env.example .env
echo "Add your YOUTUBE_API_KEY to .env file"

# Verify setup
python3 verify_setup.py
```

---

## 🆘 Troubleshooting

### Issue: "pip3: command not found"
**Solution**: Install pip first:
```bash
sudo apt install python3-pip -y
```

### Issue: "No module named 'dotenv'"
**Solution**: Install dependencies:
```bash
pip3 install -r requirements.txt
```

### Issue: "YouTube API key not found"
**Solution**: Add your API key to `.env`:
```bash
nano .env
# Add: YOUTUBE_API_KEY=your_key_here
```

### Issue: "Ollama not found"
**Solution**: Install Ollama:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama3
```

### Issue: "Permission denied"
**Solution**: Use `--user` flag:
```bash
pip3 install --user -r requirements.txt
```

---

## 📊 Installation Summary

| Step | Time | Size | Cost |
|------|------|------|------|
| Install pip | 2 min | 50 MB | Free |
| Install dependencies | 5-10 min | 500 MB | Free |
| Get YouTube API key | 2-3 min | - | Free |
| Configure .env | 1 min | - | Free |
| Install Ollama (optional) | 5-10 min | 4.7 GB | Free |
| **Total** | **15-25 min** | **~5 GB** | **Free** |

---

## ✅ What You Get After Installation

- 🎯 Automatic topic detection in YouTube videos
- 🔍 Intelligent keyword extraction
- 📺 Related video recommendations
- 🤖 AI-generated summaries
- 💾 JSON export functionality
- 📊 Complete analysis pipeline

---

## 🎉 Ready to Use!

Once installed, AutoYT will:
1. Download subtitles from any YouTube video
2. Detect when topics change
3. Recommend related educational videos
4. Generate AI summaries explaining new concepts
5. Export everything to JSON

**Start with**: `python3 examples/basic_usage.py`

---

## 📚 Need Help?

- **Quick Start**: See `QUICK_START.md`
- **Getting Started**: See `GETTING_STARTED.md`
- **Full Documentation**: See `README.md`
- **Examples**: Check `examples/basic_usage.py`

---

**Installation Guide Created**: October 25, 2024  
**AutoYT Version**: 1.0.0

