"""
Configuration management for AutoYT.

Loads environment variables and provides configuration settings
for all modules in the application.
"""

import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Configuration class for AutoYT application."""
    
    # YouTube API Configuration
    YOUTUBE_API_KEY: str = os.getenv('YOUTUBE_API_KEY', '')
    
    # LLM Provider Configuration
    LLM_PROVIDER: str = os.getenv('LLM_PROVIDER', 'openai')
    OPENAI_API_KEY: str = os.getenv('OPENAI_API_KEY', '')
    ANTHROPIC_API_KEY: str = os.getenv('ANTHROPIC_API_KEY', '')
    
    # Topic Detection Configuration
    TOPIC_SIMILARITY_THRESHOLD: float = float(os.getenv('TOPIC_SIMILARITY_THRESHOLD', '0.7'))
    SEGMENT_DURATION_SECONDS: int = int(os.getenv('SEGMENT_DURATION_SECONDS', '30'))
    MIN_TOPIC_KEYWORDS: int = int(os.getenv('MIN_TOPIC_KEYWORDS', '3'))
    
    # Recommendation Configuration
    MAX_RECOMMENDED_VIDEOS: int = int(os.getenv('MAX_RECOMMENDED_VIDEOS', '5'))
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv('LOG_LEVEL', 'INFO')
    
    @classmethod
    def validate(cls) -> tuple[bool, list[str]]:
        """
        Validate that all required configuration is present.
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Check YouTube API key
        if not cls.YOUTUBE_API_KEY:
            errors.append("YOUTUBE_API_KEY is required. Get one from: https://console.cloud.google.com/apis/credentials")
        
        # Check LLM configuration
        if cls.LLM_PROVIDER == 'openai' and not cls.OPENAI_API_KEY:
            errors.append("OPENAI_API_KEY is required when using OpenAI provider")
        elif cls.LLM_PROVIDER == 'anthropic' and not cls.ANTHROPIC_API_KEY:
            errors.append("ANTHROPIC_API_KEY is required when using Anthropic provider")
        elif cls.LLM_PROVIDER not in ['openai', 'anthropic', 'ollama']:
            errors.append(f"Invalid LLM_PROVIDER: {cls.LLM_PROVIDER}. Must be 'openai', 'anthropic', or 'ollama'")
        
        # Validate numeric ranges
        if not 0 < cls.TOPIC_SIMILARITY_THRESHOLD < 1:
            errors.append(f"TOPIC_SIMILARITY_THRESHOLD must be between 0 and 1, got {cls.TOPIC_SIMILARITY_THRESHOLD}")
        
        if cls.SEGMENT_DURATION_SECONDS < 10:
            errors.append(f"SEGMENT_DURATION_SECONDS must be at least 10, got {cls.SEGMENT_DURATION_SECONDS}")
        
        if cls.MAX_RECOMMENDED_VIDEOS < 1:
            errors.append(f"MAX_RECOMMENDED_VIDEOS must be at least 1, got {cls.MAX_RECOMMENDED_VIDEOS}")
        
        return len(errors) == 0, errors
    
    @classmethod
    def print_config(cls):
        """Print current configuration (hiding sensitive keys)."""
        print("=" * 60)
        print("AutoYT Configuration")
        print("=" * 60)
        print(f"YouTube API Key: {'✓ Set' if cls.YOUTUBE_API_KEY else '✗ Not Set'}")
        print(f"LLM Provider: {cls.LLM_PROVIDER}")
        
        if cls.LLM_PROVIDER == 'openai':
            print(f"OpenAI API Key: {'✓ Set' if cls.OPENAI_API_KEY else '✗ Not Set'}")
        elif cls.LLM_PROVIDER == 'anthropic':
            print(f"Anthropic API Key: {'✓ Set' if cls.ANTHROPIC_API_KEY else '✗ Not Set'}")
        
        print(f"\nTopic Detection:")
        print(f"  Similarity Threshold: {cls.TOPIC_SIMILARITY_THRESHOLD}")
        print(f"  Segment Duration: {cls.SEGMENT_DURATION_SECONDS}s")
        print(f"  Min Keywords: {cls.MIN_TOPIC_KEYWORDS}")
        
        print(f"\nRecommendations:")
        print(f"  Max Videos: {cls.MAX_RECOMMENDED_VIDEOS}")
        
        print(f"\nLogging:")
        print(f"  Level: {cls.LOG_LEVEL}")
        print("=" * 60)


# Create a singleton instance
config = Config()


if __name__ == "__main__":
    # Test configuration
    config.print_config()
    is_valid, errors = config.validate()
    
    if not is_valid:
        print("\n❌ Configuration Errors:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("\n✅ Configuration is valid!")

