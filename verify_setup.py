#!/usr/bin/env python3
"""
Setup Verification Script

Checks if all dependencies are installed and the system is ready to run.
"""

import sys
import os


def check_python_version():
    """Check if Python version is 3.9+"""
    print("Checking Python version...", end=" ")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (need 3.9+)")
        return False


def check_dependencies():
    """Check if all required packages are installed"""
    print("\nChecking dependencies...")
    
    required_packages = [
        ('dotenv', 'python-dotenv'),
        ('youtube_transcript_api', 'youtube-transcript-api'),
        ('sentence_transformers', 'sentence-transformers'),
        ('keybert', 'keybert'),
        ('sklearn', 'scikit-learn'),
        ('googleapiclient', 'google-api-python-client'),
        ('openai', 'openai'),
        ('anthropic', 'anthropic'),
        ('ollama', 'ollama'),
    ]
    
    missing = []
    
    for module_name, package_name in required_packages:
        try:
            __import__(module_name)
            print(f"  ✓ {package_name}")
        except ImportError:
            print(f"  ✗ {package_name} (missing)")
            missing.append(package_name)
    
    return missing


def check_env_file():
    """Check if .env file exists"""
    print("\nChecking .env file...", end=" ")
    if os.path.exists('.env'):
        print("✓ Found")
        return True
    else:
        print("✗ Not found")
        print("  Copy .env.example to .env and add your API keys")
        return False


def check_file_structure():
    """Check if all required files exist"""
    print("\nChecking file structure...")
    
    required_files = [
        'src/__init__.py',
        'src/config.py',
        'src/extractors/__init__.py',
        'src/extractors/subtitle_extractor.py',
        'src/processors/__init__.py',
        'src/processors/text_segmenter.py',
        'src/analyzers/__init__.py',
        'src/analyzers/topic_detector.py',
        'src/recommenders/__init__.py',
        'src/recommenders/youtube_recommender.py',
        'src/generators/__init__.py',
        'src/generators/summary_generator.py',
        'src/main.py',
        'examples/basic_usage.py',
        'requirements.txt',
        '.env.example',
    ]
    
    missing = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} (missing)")
            missing.append(file_path)
    
    return missing


def main():
    """Main verification function"""
    print("=" * 70)
    print("AutoYT Setup Verification")
    print("=" * 70)
    
    all_good = True
    
    # Check Python version
    if not check_python_version():
        all_good = False
    
    # Check file structure
    missing_files = check_file_structure()
    if missing_files:
        all_good = False
    
    # Check dependencies
    missing_deps = check_dependencies()
    if missing_deps:
        all_good = False
        print("\n" + "=" * 70)
        print("Missing Dependencies")
        print("=" * 70)
        print("\nInstall missing packages with:")
        print(f"  pip install {' '.join(missing_deps)}")
        print("\nOr install all dependencies:")
        print("  pip install -r requirements.txt")
    
    # Check .env file
    env_exists = check_env_file()
    if not env_exists:
        all_good = False
    
    # Final status
    print("\n" + "=" * 70)
    if all_good:
        print("✓ Setup Complete - Ready to Run!")
        print("=" * 70)
        print("\nYou can now run AutoYT:")
        print("  python src/main.py")
        print("\nOr try the examples:")
        print("  python examples/basic_usage.py")
        return 0
    else:
        print("✗ Setup Incomplete")
        print("=" * 70)
        print("\nPlease fix the issues above before running AutoYT.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

