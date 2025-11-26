#!/bin/bash

# AutoYT Installation Script
# This script installs all dependencies and sets up AutoYT

set -e  # Exit on error

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║                    AutoYT Installation Script                        ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running as root for apt commands
if [ "$EUID" -ne 0 ]; then 
    echo -e "${YELLOW}Note: You may be prompted for your password to install system packages${NC}"
    echo ""
fi

# Step 1: Check Python version
echo "════════════════════════════════════════════════════════════════════"
echo "Step 1: Checking Python version..."
echo "════════════════════════════════════════════════════════════════════"

if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo -e "${GREEN}✓${NC} Python 3 found: $PYTHON_VERSION"
else
    echo -e "${RED}✗${NC} Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Step 2: Install pip
echo ""
echo "════════════════════════════════════════════════════════════════════"
echo "Step 2: Installing pip (Python package manager)..."
echo "════════════════════════════════════════════════════════════════════"

if command -v pip3 &> /dev/null; then
    echo -e "${GREEN}✓${NC} pip3 already installed"
else
    echo "Installing pip3..."
    sudo apt update
    sudo apt install python3-pip -y
    echo -e "${GREEN}✓${NC} pip3 installed successfully"
fi

# Step 3: Install Python dependencies
echo ""
echo "════════════════════════════════════════════════════════════════════"
echo "Step 3: Installing Python dependencies..."
echo "════════════════════════════════════════════════════════════════════"
echo "This may take 5-10 minutes and download ~500 MB..."
echo ""

pip3 install --user python-dotenv youtube-transcript-api sentence-transformers keybert scikit-learn google-api-python-client openai anthropic requests

echo ""
echo -e "${GREEN}✓${NC} Python dependencies installed successfully"

# Step 4: Setup .env file
echo ""
echo "════════════════════════════════════════════════════════════════════"
echo "Step 4: Setting up configuration..."
echo "════════════════════════════════════════════════════════════════════"

if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✓${NC} Created .env file from template"
    echo ""
    echo -e "${YELLOW}⚠ IMPORTANT: You need to add your YouTube API key to .env${NC}"
    echo ""
    echo "To get a YouTube API key:"
    echo "1. Go to: https://console.cloud.google.com/apis/credentials"
    echo "2. Create a project and enable YouTube Data API v3"
    echo "3. Create an API key"
    echo "4. Add it to .env file: YOUTUBE_API_KEY=your_key_here"
    echo ""
else
    echo -e "${GREEN}✓${NC} .env file already exists"
fi

# Step 5: Ask about Ollama
echo ""
echo "════════════════════════════════════════════════════════════════════"
echo "Step 5: Install Ollama for FREE AI summaries? (Optional)"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "Ollama provides FREE local AI summaries (no API key needed)"
echo "Size: ~4.7 GB | Time: 5-10 minutes"
echo ""
read -p "Install Ollama? (y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Installing Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
    
    echo ""
    echo "Downloading Llama 3 model..."
    ollama pull llama3
    
    echo -e "${GREEN}✓${NC} Ollama installed successfully"
    echo ""
    echo "Set LLM_PROVIDER=ollama in your .env file to use it"
else
    echo "Skipped Ollama installation"
    echo ""
    echo "You can use OpenAI or Anthropic instead:"
    echo "- OpenAI: Add OPENAI_API_KEY to .env and set LLM_PROVIDER=openai"
    echo "- Anthropic: Add ANTHROPIC_API_KEY to .env and set LLM_PROVIDER=anthropic"
fi

# Step 6: Verify installation
echo ""
echo "════════════════════════════════════════════════════════════════════"
echo "Step 6: Verifying installation..."
echo "════════════════════════════════════════════════════════════════════"
echo ""

python3 verify_setup.py

# Final message
echo ""
echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║                    ✅ Installation Complete!                         ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo ""
echo "1. Add your YouTube API key to .env:"
echo "   nano .env"
echo ""
echo "2. Run your first analysis:"
echo "   python3 examples/basic_usage.py"
echo ""
echo "3. Or analyze a specific video:"
echo "   python3 src/main.py"
echo ""
echo "📚 Documentation:"
echo "   - Quick Start: QUICK_START.md"
echo "   - Getting Started: GETTING_STARTED.md"
echo "   - Full Guide: README.md"
echo ""
echo "🎉 Happy analyzing!"
echo ""

