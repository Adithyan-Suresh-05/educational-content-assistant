"""
Study Guide Generator - creates comprehensive study guides.
"""

from typing import List, Optional, Dict, Any
from ..models.study_guide import StudyGuide
from .base_generator import BaseGenerator
from ..exceptions import GenerationError


class StudyGuideGenerator(BaseGenerator):
    """
    Generates comprehensive study guides.
    """
    
    def generate(
        self,
        subject: str,
        topic: str,
        include_diagrams: bool = True,
        include_practice_questions: bool = True,
        **kwargs
    ) -> StudyGuide:
        """
        Generate a study guide.
        
        Args:
            subject: Subject area
            topic: Topic to cover
            include_diagrams: Include visual aids
            include_practice_questions: Include practice questions
            **kwargs: Additional parameters
            
        Returns:
            StudyGuide object
        """
        params = {"subject": subject, "topic": topic}
        self._validate_parameters(params, ["subject", "topic"])
        
        # Check cache
        cache_key = self._generate_cache_key(params)
        cached = self._get_from_cache(cache_key)
        if cached:
            return cached
        
        try:
            # Generate study guide content
            key_concepts = self._generate_key_concepts(subject, topic)
            detailed_notes = self._generate_detailed_notes(subject, topic)
            vocabulary = self._generate_vocabulary(topic)
            
            practice_questions = []
            if include_practice_questions:
                practice_questions = self._generate_practice_questions(topic)
            
            diagrams = []
            if include_diagrams:
                diagrams = self._suggest_diagrams(topic)
            
            study_guide = StudyGuide(
                title=f"{subject}: {topic} Study Guide",
                subject=subject,
                topic=topic,
                key_concepts=key_concepts,
                detailed_notes=detailed_notes,
                vocabulary=vocabulary,
                practice_questions=practice_questions,
                diagrams=diagrams,
                summary=self._generate_summary(topic),
                resources=self._suggest_resources(subject, topic),
                tips=self._generate_study_tips(topic)
            )
            
            # Save to cache
            self._save_to_cache(cache_key, study_guide)
            
            return study_guide
            
        except Exception as e:
            raise GenerationError(f"Failed to generate study guide: {str(e)}")
    
    def _generate_key_concepts(self, subject: str, topic: str) -> List[str]:
        """Generate key concepts for the topic."""
        return [
            f"Main concept 1 of {topic}",
            f"Main concept 2 of {topic}",
            f"Main concept 3 of {topic}",
            f"Applications of {topic} in {subject}"
        ]
    
    def _generate_detailed_notes(self, subject: str, topic: str) -> Dict[str, str]:
        """Generate detailed notes."""
        return {
            "Introduction": f"Overview of {topic} in {subject}.",
            "Main Content": f"Detailed explanation of {topic} concepts and principles.",
            "Examples": f"Real-world examples demonstrating {topic}.",
            "Common Misconceptions": f"Common mistakes students make with {topic}."
        }
    
    def _generate_vocabulary(self, topic: str) -> Dict[str, str]:
        """Generate vocabulary terms."""
        return {
            f"{topic} Term 1": "Definition of first key term",
            f"{topic} Term 2": "Definition of second key term",
            f"{topic} Term 3": "Definition of third key term"
        }
    
    def _generate_practice_questions(self, topic: str) -> List[Dict[str, Any]]:
        """Generate practice questions."""
        return [
            {"question": f"What is {topic}?", "answer": f"Explanation of {topic}"},
            {"question": f"How is {topic} used?", "answer": f"Applications of {topic}"},
            {"question": f"Why is {topic} important?", "answer": f"Significance of {topic}"}
        ]
    
    def _suggest_diagrams(self, topic: str) -> List[str]:
        """Suggest visual aids."""
        return [
            f"Diagram showing {topic} components",
            f"Flow chart of {topic} process",
            f"Comparison chart of {topic} concepts"
        ]
    
    def _generate_summary(self, topic: str) -> str:
        """Generate a summary."""
        return f"In summary, {topic} is a fundamental concept that encompasses multiple important principles and applications."
    
    def _suggest_resources(self, subject: str, topic: str) -> List[str]:
        """Suggest additional resources."""
        return [
            f"Textbook chapter on {topic}",
            f"Online videos about {topic}",
            f"Practice problems for {topic}"
        ]
    
    def _generate_study_tips(self, topic: str) -> List[str]:
        """Generate study tips."""
        return [
            f"Review {topic} concepts daily",
            "Practice with examples and problems",
            "Create flashcards for key terms",
            "Teach the concept to someone else"
        ]
