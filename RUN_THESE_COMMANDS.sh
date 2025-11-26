#!/bin/bash

# AutoYT - EXACT COMMANDS TO RUN
# Copy and paste these commands one by one into your terminal

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║              AUTOYT - INSTALLATION COMMANDS                          ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""
echo "Run these commands in order:"
echo ""

# Command 1
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 1: Install pip"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "sudo apt update && sudo apt install python3-pip python3-venv -y"
echo ""

# Command 2
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 2: Install all Python packages"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "pip3 install --break-system-packages python-dotenv youtube-transcript-api sentence-transformers keybert scikit-learn google-api-python-client openai anthropic requests"
echo ""
echo "OR if you prefer using a virtual environment (recommended):"
echo ""
echo "python3 -m venv venv"
echo "source venv/bin/activate"
echo "pip install -r requirements.txt"
echo ""

# Command 3
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 3: Setup configuration"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "cp .env.example .env"
echo ""

# Command 4
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 4: Add your YouTube API key"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "Get API key from: https://console.cloud.google.com/apis/credentials"
echo ""
echo "Then edit .env:"
echo "nano .env"
echo ""
echo "Add this line:"
echo "YOUTUBE_API_KEY=your_actual_key_here"
echo ""

# Command 5
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 5: Verify installation"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "python3 verify_setup.py"
echo ""

# Command 6
echo "════════════════════════════════════════════════════════════════════"
echo "COMMAND 6: Run your first analysis!"
echo "════════════════════════════════════════════════════════════════════"
echo ""
echo "python3 examples/basic_usage.py"
echo ""

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║                                                                      ║"
echo "║  That's it! Copy these commands and run them in your terminal.       ║"
echo "║                                                                      ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"

