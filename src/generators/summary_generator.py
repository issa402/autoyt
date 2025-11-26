"""
Summary Generator Module

Generates contextual summaries for topic transitions using LLMs.
Supports multiple providers: OpenAI, Anthropic, and Ollama (local).
"""

from typing import Dict, List, Tuple, Optional


class SummaryGenerator:
    """Generate contextual summaries for topic transitions."""
    
    def __init__(self, provider: str = 'openai', api_key: Optional[str] = None):
        """
        Initialize the SummaryGenerator.
        
        Args:
            provider: LLM provider ('openai', 'anthropic', or 'ollama')
            api_key: API key for the provider (not needed for ollama)
        
        Raises:
            ValueError: If provider is invalid or API key is missing
        """
        self.provider = provider.lower()
        
        if self.provider not in ['openai', 'anthropic', 'ollama']:
            raise ValueError(
                f"Invalid provider: {provider}\n"
                "Must be 'openai', 'anthropic', or 'ollama'"
            )
        
        self._init_client(api_key)
        print(f"✓ SummaryGenerator initialized with {self.provider} provider")
    
    def _init_client(self, api_key: Optional[str]):
        """Initialize the appropriate LLM client."""
        if self.provider == 'openai':
            if not api_key:
                raise ValueError(
                    "OpenAI API key is required.\n"
                    "Get one from: https://platform.openai.com/api-keys"
                )
            
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=api_key)
            except ImportError:
                raise ImportError(
                    "OpenAI package not installed.\n"
                    "Install with: pip install openai"
                )
        
        elif self.provider == 'anthropic':
            if not api_key:
                raise ValueError(
                    "Anthropic API key is required.\n"
                    "Get one from: https://console.anthropic.com/"
                )
            
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=api_key)
            except ImportError:
                raise ImportError(
                    "Anthropic package not installed.\n"
                    "Install with: pip install anthropic"
                )
        
        elif self.provider == 'ollama':
            try:
                import ollama
                self.client = ollama
                # Test connection
                try:
                    self.client.list()
                except Exception as e:
                    print(f"Warning: Could not connect to Ollama: {e}")
                    print("Make sure Ollama is running: ollama serve")
            except ImportError:
                raise ImportError(
                    "Ollama package not installed.\n"
                    "Install with: pip install ollama"
                )
    
    def _build_prompt(
        self,
        original_topic: str,
        new_topic: str,
        context_text: str,
        keywords: List[Tuple[str, float]]
    ) -> str:
        """
        Build prompt for LLM.
        
        Args:
            original_topic: Previous topic
            new_topic: New topic being introduced
            context_text: Text from the video segment
            keywords: List of (keyword, score) tuples
        
        Returns:
            Formatted prompt string
        """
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

Be clear, educational, and contextual. Do not use phrases like "in this video" or "the speaker mentions"."""
        
        return prompt
    
    def generate(
        self,
        transition: Dict,
        max_tokens: int = 150,
        temperature: float = 0.7
    ) -> str:
        """
        Generate summary for a topic transition.
        
        Args:
            transition: Transition dictionary with:
                - old_topic: Previous topic
                - new_topic: New topic
                - new_segment: Segment data with 'text'
                - new_keywords: List of (keyword, score) tuples
            max_tokens: Maximum length of summary
            temperature: Creativity parameter (0-1)
        
        Returns:
            Generated summary text
        """
        # Build prompt
        prompt = self._build_prompt(
            original_topic=transition['old_topic'],
            new_topic=transition['new_topic'],
            context_text=transition['new_segment']['text'][:500],
            keywords=transition['new_keywords']
        )
        
        try:
            if self.provider == 'openai':
                return self._generate_openai(prompt, max_tokens, temperature)
            elif self.provider == 'anthropic':
                return self._generate_anthropic(prompt, max_tokens, temperature)
            elif self.provider == 'ollama':
                return self._generate_ollama(prompt, max_tokens)
        
        except Exception as e:
            print(f"Error generating summary: {e}")
            # Return fallback summary
            return self._generate_fallback(transition)
    
    def _generate_openai(
        self,
        prompt: str,
        max_tokens: int,
        temperature: float
    ) -> str:
        """Generate summary using OpenAI."""
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            temperature=temperature
        )
        return response.choices[0].message.content.strip()
    
    def _generate_anthropic(
        self,
        prompt: str,
        max_tokens: int,
        temperature: float
    ) -> str:
        """Generate summary using Anthropic Claude."""
        response = self.client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text.strip()
    
    def _generate_ollama(self, prompt: str, max_tokens: int) -> str:
        """Generate summary using Ollama (local)."""
        response = self.client.chat(
            model='llama3',
            messages=[{'role': 'user', 'content': prompt}],
            options={'num_predict': max_tokens}
        )
        return response['message']['content'].strip()
    
    def _generate_fallback(self, transition: Dict) -> str:
        """Generate a simple fallback summary without LLM."""
        new_topic = transition['new_topic']
        old_topic = transition['old_topic']
        keywords = ', '.join([kw[0] for kw in transition['new_keywords'][:3]])
        
        return (
            f"The video transitions from discussing {old_topic} to {new_topic}. "
            f"Key concepts include: {keywords}. "
            f"This topic is relevant for understanding the broader context of {old_topic}."
        )
    
    def generate_batch(
        self,
        transitions: List[Dict],
        max_tokens: int = 150,
        temperature: float = 0.7
    ) -> List[str]:
        """
        Generate summaries for multiple transitions.
        
        Args:
            transitions: List of transition dictionaries
            max_tokens: Maximum length per summary
            temperature: Creativity parameter
        
        Returns:
            List of generated summaries
        """
        summaries = []
        
        for i, transition in enumerate(transitions, 1):
            print(f"Generating summary {i}/{len(transitions)}...")
            summary = self.generate(transition, max_tokens, temperature)
            summaries.append(summary)
        
        return summaries


if __name__ == "__main__":
    # Test the summary generator
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    print("Testing SummaryGenerator...")
    print("=" * 60)
    
    # Get provider and API key from environment
    provider = os.getenv('LLM_PROVIDER', 'openai')
    
    if provider == 'openai':
        api_key = os.getenv('OPENAI_API_KEY')
    elif provider == 'anthropic':
        api_key = os.getenv('ANTHROPIC_API_KEY')
    else:
        api_key = None
    
    if not api_key and provider != 'ollama':
        print(f"❌ Error: API key not found for {provider}")
        print("Please set it in your .env file or use 'ollama' provider")
        print("\nTesting with fallback summary instead...")
        provider = 'fallback'
    
    # Create sample transition
    sample_transition = {
        'old_topic': 'fastapi',
        'new_topic': 'async programming',
        'new_segment': {
            'text': 'Now let us talk about async programming in Python. Async allows you to write concurrent code using async and await keywords. This is essential for building high-performance web applications.'
        },
        'new_keywords': [
            ('async programming', 0.92),
            ('concurrent code', 0.85),
            ('await keywords', 0.78)
        ]
    }
    
    if provider != 'fallback':
        print(f"\n1. Initializing SummaryGenerator with {provider}...")
        try:
            generator = SummaryGenerator(provider=provider, api_key=api_key)
            
            print("\n2. Generating summary...")
            summary = generator.generate(sample_transition)
            
            print("\n3. Generated Summary:")
            print("-" * 60)
            print(summary)
            print("-" * 60)
        except Exception as e:
            print(f"Error: {e}")
            print("\nUsing fallback summary...")
            generator = SummaryGenerator(provider='openai', api_key='dummy')
            summary = generator._generate_fallback(sample_transition)
            print("\n3. Fallback Summary:")
            print("-" * 60)
            print(summary)
            print("-" * 60)
    else:
        print("\n1. Using fallback summary (no LLM)...")
        generator = SummaryGenerator(provider='openai', api_key='dummy')
        summary = generator._generate_fallback(sample_transition)
        print("\n2. Fallback Summary:")
        print("-" * 60)
        print(summary)
        print("-" * 60)
    
    print("\n" + "=" * 60)
    print("SummaryGenerator test complete!")

