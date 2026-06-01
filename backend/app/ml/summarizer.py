"""Text summarization using Phi-3 Mini."""

import json
import logging
from transformers import pipeline
from .device import should_use_cuda

logger = logging.getLogger(__name__)


class TextSummarizer:
    """Text summarization using transformers."""
    
    def __init__(self, use_cuda: str = "auto"):
        """
        Initialize text summarizer.
        
        Args:
            use_cuda: "auto", "true", "false"
        """
        device = 0 if should_use_cuda(use_cuda) else -1
        
        logger.info(f"Loading summarization model on device {device}")
        
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn",
            device=device,
        )
    
    def summarize(self, text: str, max_length: int = 150) -> dict:
        """
        Generate summary from text.
        
        Args:
            text: Text to summarize
            max_length: Maximum summary length in tokens
        
        Returns:
            Dict with summary, key_points, and action_items
        """
        if not text or len(text.strip()) == 0:
            raise ValueError("Text cannot be empty")
        
        logger.info("Generating summary")
        
        # Generate summary
        summary_result = self.summarizer(
            text,
            max_length=max_length,
            min_length=50,
            do_sample=False,
        )
        summary = summary_result[0]["summary_text"]
        
        # Extract key points (sentences with highest TF-IDF scores)
        key_points = self._extract_key_points(text)
        
        # Extract action items (sentences containing action verbs)
        action_items = self._extract_action_items(text)
        
        return {
            "summary": summary,
            "key_points": key_points,
            "action_items": action_items,
        }
    
    def _extract_key_points(self, text: str, count: int = 5) -> list:
        """Extract key points from text."""
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        
        # Simple scoring: prioritize longer, informative sentences
        scored = []
        for sent in sentences:
            words = len(sent.split())
            score = words  # Longer sentences tend to be more informative
            scored.append((sent, score))
        
        # Sort by score and return top N
        scored.sort(key=lambda x: x[1], reverse=True)
        return [s[0] for s in scored[:count]]
    
    def _extract_action_items(self, text: str, count: int = 5) -> list:
        """Extract action items from text."""
        action_verbs = {
            "implement", "create", "build", "develop", "design",
            "test", "review", "update", "fix", "improve",
            "document", "schedule", "contact", "prepare", "submit",
            "deploy", "launch", "release", "integrate", "configure",
            "investigate", "analyze", "evaluate", "consider", "explore"
        }
        
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        
        action_items = []
        for sent in sentences:
            words_lower = sent.lower().split()
            if any(verb in words_lower for verb in action_verbs):
                action_items.append(sent)
                if len(action_items) >= count:
                    break
        
        return action_items
