"""
Topic Detector Module

Detects topics and topic transitions in video segments using:
- Sentence Transformers for semantic embeddings
- KeyBERT for keyword extraction
- Cosine similarity for transition detection
"""

import numpy as np
from typing import List, Dict, Tuple
from sentence_transformers import SentenceTransformer
from keybert import KeyBERT
from sklearn.metrics.pairwise import cosine_similarity


class TopicDetector:
    """Detect topics and topic transitions in video segments."""
    
    def __init__(
        self,
        similarity_threshold: float = 0.7,
        min_keywords: int = 3,
        embedding_model: str = 'all-MiniLM-L6-v2'
    ):
        """
        Initialize the TopicDetector.
        
        Args:
            similarity_threshold: Threshold for detecting topic changes (0-1)
                                 Lower = more sensitive to changes
            min_keywords: Minimum number of keywords to extract per segment
            embedding_model: Name of sentence transformer model to use
        """
        if not 0 < similarity_threshold < 1:
            raise ValueError("similarity_threshold must be between 0 and 1")
        
        if min_keywords < 1:
            raise ValueError("min_keywords must be at least 1")
        
        self.similarity_threshold = similarity_threshold
        self.min_keywords = min_keywords
        
        print(f"Loading embedding model: {embedding_model}...")
        self.embedding_model = SentenceTransformer(embedding_model)
        
        print("Loading keyword extraction model...")
        self.keyword_model = KeyBERT(model=embedding_model)
        
        print("✓ TopicDetector initialized successfully!")
    
    def extract_keywords(
        self,
        text: str,
        top_n: int = 5,
        use_maxsum: bool = True
    ) -> List[Tuple[str, float]]:
        """
        Extract keywords from text.
        
        Args:
            text: Input text
            top_n: Number of keywords to extract
            use_maxsum: Use Max Sum Similarity for diversity
        
        Returns:
            List of (keyword, score) tuples
        """
        if not text or not text.strip():
            return []
        
        try:
            keywords = self.keyword_model.extract_keywords(
                text,
                keyphrase_ngram_range=(1, 2),
                stop_words='english',
                top_n=max(top_n, self.min_keywords),
                use_maxsum=use_maxsum,
                nr_candidates=20
            )
            return keywords
        except Exception as e:
            print(f"Warning: Keyword extraction failed: {e}")
            return []
    
    def get_embeddings(self, texts: List[str]) -> np.ndarray:
        """
        Convert texts to semantic embeddings.
        
        Args:
            texts: List of text strings
        
        Returns:
            Numpy array of embeddings (shape: [n_texts, embedding_dim])
        """
        if not texts:
            return np.array([])
        
        # Filter out empty texts
        valid_texts = [t if t.strip() else "empty" for t in texts]
        
        embeddings = self.embedding_model.encode(
            valid_texts,
            show_progress_bar=False,
            convert_to_numpy=True
        )
        
        return embeddings
    
    def calculate_similarity(
        self,
        embedding1: np.ndarray,
        embedding2: np.ndarray
    ) -> float:
        """
        Calculate cosine similarity between two embeddings.
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
        
        Returns:
            Similarity score (0-1)
        """
        similarity = cosine_similarity(
            embedding1.reshape(1, -1),
            embedding2.reshape(1, -1)
        )[0][0]
        
        return float(similarity)
    
    def detect_transitions(
        self,
        segments: List[Dict],
        extract_keywords_for_all: bool = False
    ) -> List[Dict]:
        """
        Detect topic transitions between segments.
        
        Args:
            segments: List of segment dictionaries from TextSegmenter
            extract_keywords_for_all: If True, extract keywords for all segments
                                     If False, only for transitions
        
        Returns:
            List of transition dictionaries with:
                - 'timestamp': Time of transition (float)
                - 'segment_index': Index of new segment
                - 'similarity_score': Similarity with previous segment (float)
                - 'old_segment': Previous segment data
                - 'new_segment': New segment data
                - 'old_keywords': Keywords from previous segment
                - 'new_keywords': Keywords from new segment
                - 'old_topic': Main topic from previous segment (str)
                - 'new_topic': Main topic from new segment (str)
        """
        if len(segments) < 2:
            print("Warning: Need at least 2 segments to detect transitions")
            return []
        
        print(f"Analyzing {len(segments)} segments for topic transitions...")
        
        # Extract text from all segments
        texts = [seg['text'] for seg in segments]
        
        # Get embeddings for all segments
        print("Generating semantic embeddings...")
        embeddings = self.get_embeddings(texts)
        
        if len(embeddings) == 0:
            print("Error: Failed to generate embeddings")
            return []
        
        # Detect transitions
        transitions = []
        print(f"Detecting transitions (threshold: {self.similarity_threshold})...")
        
        for i in range(1, len(segments)):
            # Calculate similarity between consecutive segments
            similarity = self.calculate_similarity(
                embeddings[i-1],
                embeddings[i]
            )
            
            # Check if this is a topic transition
            if similarity < self.similarity_threshold:
                print(f"  ✓ Transition detected at {segments[i]['start']:.1f}s (similarity: {similarity:.3f})")
                
                # Extract keywords for both segments
                old_keywords = self.extract_keywords(segments[i-1]['text'])
                new_keywords = self.extract_keywords(segments[i]['text'])
                
                # Determine main topics
                old_topic = old_keywords[0][0] if old_keywords else 'unknown'
                new_topic = new_keywords[0][0] if new_keywords else 'unknown'
                
                transition = {
                    'timestamp': segments[i]['start'],
                    'segment_index': i,
                    'similarity_score': similarity,
                    'old_segment': segments[i-1],
                    'new_segment': segments[i],
                    'old_keywords': old_keywords,
                    'new_keywords': new_keywords,
                    'old_topic': old_topic,
                    'new_topic': new_topic
                }
                
                transitions.append(transition)
        
        print(f"Found {len(transitions)} topic transitions")
        return transitions
    
    def get_topic_summary(self, transition: Dict) -> str:
        """
        Get a human-readable summary of a topic transition.
        
        Args:
            transition: Transition dictionary from detect_transitions()
        
        Returns:
            Summary string
        """
        old_kw = ', '.join([kw[0] for kw in transition['old_keywords'][:3]])
        new_kw = ', '.join([kw[0] for kw in transition['new_keywords'][:3]])
        
        summary = (
            f"Topic Transition at {transition['timestamp']:.1f}s\n"
            f"  From: {transition['old_topic']} ({old_kw})\n"
            f"  To: {transition['new_topic']} ({new_kw})\n"
            f"  Similarity: {transition['similarity_score']:.3f}"
        )
        
        return summary


if __name__ == "__main__":
    # Test the topic detector
    print("Testing TopicDetector...")
    print("=" * 60)
    
    # Create sample segments
    sample_segments = [
        {
            'start': 0, 'end': 30,
            'text': 'Welcome to this FastAPI tutorial. FastAPI is a modern web framework for building APIs with Python. It is very fast and easy to use.',
            'subtitle_count': 5
        },
        {
            'start': 30, 'end': 60,
            'text': 'FastAPI uses type hints and Pydantic for data validation. This makes your code more robust and easier to maintain.',
            'subtitle_count': 4
        },
        {
            'start': 60, 'end': 90,
            'text': 'Now let us talk about async programming in Python. Async allows you to write concurrent code using async and await keywords.',
            'subtitle_count': 5
        },
        {
            'start': 90, 'end': 120,
            'text': 'Asynchronous programming is essential for building high-performance web applications. It allows handling multiple requests simultaneously.',
            'subtitle_count': 4
        }
    ]
    
    print("\n1. Initializing TopicDetector...")
    detector = TopicDetector(similarity_threshold=0.7)
    
    print("\n2. Testing Keyword Extraction:")
    test_text = sample_segments[0]['text']
    keywords = detector.extract_keywords(test_text, top_n=5)
    print(f"Keywords from first segment:")
    for kw, score in keywords:
        print(f"  - {kw}: {score:.3f}")
    
    print("\n3. Testing Topic Transition Detection:")
    transitions = detector.detect_transitions(sample_segments)
    
    print(f"\n4. Transition Summaries:")
    for i, transition in enumerate(transitions, 1):
        print(f"\nTransition {i}:")
        print(detector.get_topic_summary(transition))
    
    print("\n" + "=" * 60)
    print("TopicDetector test complete!")

