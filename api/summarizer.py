"""
Summarizer Service
Core summarization logic using NLP & CNN
"""

import re
import asyncio
from typing import Dict, Literal
import numpy as np

class SummarizerService:
    """
    Main summarization service
    
    In production, this would integrate with:
    - Pre-trained transformer models (T5, BART, PEGASUS)
    - CNN models for feature extraction
    - Evaluation metrics (ROUGE, BERTScore)
    """
    
    def __init__(self):
        self.models_loaded = False
        # In production, load models here
        # self.load_models()
    
    async def summarize(
        self,
        text: str,
        length: Literal["short", "medium", "long"] = "medium",
        language: str = "en",
        cnn_mode: bool = True
    ) -> Dict:
        """
        Generate summary from input text
        
        Args:
            text: Input text to summarize
            length: Desired summary length (short/medium/long)
            language: Language code
            cnn_mode: Whether to use CNN-enhanced processing
        
        Returns:
            Dictionary with summary and metrics
        """
        # Preprocessing
        processed_text = self.preprocess_text(text)
        
        # Determine compression ratio based on length
        compression_ratios = {
            "short": 0.25,  # 20-30% of original
            "medium": 0.45,  # 40-50% of original
            "long": 0.65    # 60-70% of original
        }
        target_ratio = compression_ratios.get(length, 0.45)
        
        # Generate summary
        if cnn_mode:
            summary = await self.cnn_enhanced_summarize(processed_text, target_ratio)
        else:
            summary = await self.basic_summarize(processed_text, target_ratio)
        
        # Calculate metrics
        metrics = self.calculate_metrics(text, summary)
        
        return {
            "summary": summary,
            "metrics": metrics
        }
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess input text:
        - Clean whitespace
        - Preserve formulas and definitions
        - Sentence segmentation
        """
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        # Preserve formulas (basic pattern matching)
        # In production, use more sophisticated LaTeX/formula detection
        
        return text
    
    async def cnn_enhanced_summarize(self, text: str, target_ratio: float) -> str:
        """
        CNN-enhanced summarization
        
        In production:
        1. Extract features using CNN
        2. Score sentence importance
        3. Select top sentences
        4. Generate abstractive summary using transformer
        """
        # For demo: Hybrid approach
        sentences = self.split_sentences(text)
        
        if len(sentences) <= 3:
            return text
        
        # Simple extractive summarization (demo)
        num_sentences = max(1, int(len(sentences) * target_ratio))
        
        # Score sentences (simplified - in production use CNN)
        scored_sentences = self.score_sentences(sentences)
        
        # Select top sentences
        selected_sentences = sorted(
            scored_sentences,
            key=lambda x: x[1],
            reverse=True
        )[:num_sentences]
        
        # Sort by original order
        selected_sentences.sort(key=lambda x: x[2])
        
        # Generate summary
        summary = ' '.join([s[0] for s in selected_sentences])
        
        # Post-process
        summary = self.post_process_summary(summary)
        
        return summary
    
    async def basic_summarize(self, text: str, target_ratio: float) -> str:
        """
        Basic summarization without CNN enhancement
        """
        sentences = self.split_sentences(text)
        
        if len(sentences) <= 3:
            return text
        
        num_sentences = max(1, int(len(sentences) * target_ratio))
        
        # Simple approach: take first and last sentences + middle
        if num_sentences >= len(sentences):
            return text
        
        selected = []
        selected.append(sentences[0])  # First sentence
        
        if num_sentences > 1:
            # Middle sentences
            step = len(sentences) // num_sentences
            for i in range(1, num_sentences - 1):
                idx = min(i * step, len(sentences) - 1)
                if sentences[idx] not in selected:
                    selected.append(sentences[idx])
            
            # Last sentence
            if sentences[-1] not in selected:
                selected.append(sentences[-1])
        
        summary = ' '.join(selected[:num_sentences])
        summary = self.post_process_summary(summary)
        
        return summary
    
    def split_sentences(self, text: str) -> list:
        """Split text into sentences"""
        # Simple sentence splitting
        sentences = re.split(r'[.!?]+\s+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return sentences
    
    def score_sentences(self, sentences: list) -> list:
        """
        Score sentences for importance
        
        In production, this would use CNN to extract features
        """
        scored = []
        
        for idx, sentence in enumerate(sentences):
            score = 0.0
            
            # Length factor (prefer medium-length sentences)
            length = len(sentence.split())
            if 10 <= length <= 30:
                score += 0.2
            
            # Keyword density (simplified)
            keywords = ['important', 'key', 'main', 'significant', 'essential', 
                       'critical', 'primary', 'fundamental', 'conclusion', 'summary']
            keyword_count = sum(1 for kw in keywords if kw.lower() in sentence.lower())
            score += keyword_count * 0.1
            
            # Position factor (first and last sentences are important)
            if idx == 0 or idx == len(sentences) - 1:
                score += 0.3
            
            # Capitalization (proper nouns, definitions)
            caps_ratio = sum(1 for c in sentence if c.isupper()) / len(sentence) if sentence else 0
            if 0.05 <= caps_ratio <= 0.2:
                score += 0.1
            
            scored.append((sentence, score, idx))
        
        return scored
    
    def post_process_summary(self, summary: str) -> str:
        """Post-process summary for better readability"""
        # Remove extra whitespace
        summary = re.sub(r'\s+', ' ', summary)
        summary = summary.strip()
        
        # Ensure proper punctuation
        if summary and summary[-1] not in '.!?':
            summary += '.'
        
        return summary
    
    def calculate_metrics(self, original: str, summary: str) -> Dict:
        """
        Calculate evaluation metrics
        
        In production, use actual ROUGE and BERTScore libraries
        """
        # Simplified metric calculation for demo
        # In production, use: rouge_score, bert_score libraries
        
        original_words = set(original.lower().split())
        summary_words = set(summary.lower().split())
        
        # ROUGE-1 (unigram overlap)
        if original_words:
            rouge1 = len(original_words & summary_words) / len(original_words)
        else:
            rouge1 = 0.0
        
        # ROUGE-2 (bigram overlap) - simplified
        original_bigrams = set(zip(original.lower().split()[:-1], original.lower().split()[1:]))
        summary_bigrams = set(zip(summary.lower().split()[:-1], summary.lower().split()[1:]))
        if original_bigrams:
            rouge2 = len(original_bigrams & summary_bigrams) / len(original_bigrams)
        else:
            rouge2 = 0.0
        
        # BERTScore (simulated - in production use bert_score library)
        # This is a placeholder - actual BERTScore requires model inference
        bertscore = min(0.95, rouge1 * 1.1)  # Simulated
        
        return {
            "rouge1": round(rouge1, 3),
            "rouge2": round(rouge2, 3),
            "bertscore": round(bertscore, 3)
        }

