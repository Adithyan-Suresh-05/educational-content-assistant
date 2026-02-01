"""
Quiz Generator - creates quizzes and assessments.
"""

from typing import List, Optional, Dict, Any
from ..models.quiz import Quiz, Question
from .base_generator import BaseGenerator
from ..exceptions import GenerationError
import random


class QuizGenerator(BaseGenerator):
    """
    Generates quizzes with various question types.
    """
    
    def generate(
        self,
        topic: str,
        question_types: Optional[List[str]] = None,
        num_questions: int = 10,
        difficulty: str = "intermediate",
        **kwargs
    ) -> Quiz:
        """
        Generate a quiz.
        
        Args:
            topic: Quiz topic
            question_types: Types of questions to include
            num_questions: Number of questions
            difficulty: Difficulty level
            **kwargs: Additional parameters
            
        Returns:
            Quiz object
        """
        if question_types is None:
            question_types = ["multiple_choice"]
        
        params = {"topic": topic}
        self._validate_parameters(params, ["topic"])
        
        # Check cache
        cache_params = {**params, "num_questions": num_questions, "difficulty": difficulty}
        cache_key = self._generate_cache_key(cache_params)
        cached = self._get_from_cache(cache_key)
        if cached:
            return cached
        
        # Generate quiz
        try:
            questions = self._generate_questions(topic, question_types, num_questions, difficulty)
            
            quiz = Quiz(
                title=f"{topic} Quiz",
                topic=topic,
                questions=questions,
                difficulty=difficulty,
                estimated_time=f"{num_questions * 2} minutes",
                instructions="Answer all questions to the best of your ability."
            )
            
            # Calculate total points
            quiz.total_points = sum(q.points for q in questions)
            
            # Generate answer key
            quiz.answer_key = {
                f"Question {i+1}": {
                    "answer": q.correct_answer,
                    "explanation": q.explanation
                }
                for i, q in enumerate(questions)
            }
            
            # Save to cache
            self._save_to_cache(cache_key, quiz)
            
            return quiz
            
        except Exception as e:
            raise GenerationError(f"Failed to generate quiz: {str(e)}")
    
    def _generate_questions(
        self,
        topic: str,
        question_types: List[str],
        num_questions: int,
        difficulty: str
    ) -> List[Question]:
        """Generate quiz questions."""
        questions = []
        
        # Distribute questions across types
        questions_per_type = num_questions // len(question_types)
        remainder = num_questions % len(question_types)
        
        for i, qtype in enumerate(question_types):
            count = questions_per_type + (1 if i < remainder else 0)
            
            for _ in range(count):
                if qtype == "multiple_choice":
                    question = self._generate_multiple_choice(topic, difficulty)
                elif qtype == "true_false":
                    question = self._generate_true_false(topic, difficulty)
                elif qtype == "short_answer":
                    question = self._generate_short_answer(topic, difficulty)
                elif qtype == "essay":
                    question = self._generate_essay(topic, difficulty)
                else:
                    question = self._generate_multiple_choice(topic, difficulty)
                
                questions.append(question)
        
        return questions
    
    def _generate_multiple_choice(self, topic: str, difficulty: str) -> Question:
        """Generate a multiple choice question."""
        # In production, this would use AI to generate real questions
        return Question(
            type="multiple_choice",
            text=f"Which of the following is true about {topic}?",
            options=[
                f"Option A related to {topic}",
                f"Option B related to {topic}",
                f"Option C related to {topic}",
                f"Option D related to {topic}"
            ],
            correct_answer="A",
            points=2,
            explanation=f"The correct answer demonstrates understanding of {topic}.",
            difficulty=difficulty
        )
    
    def _generate_true_false(self, topic: str, difficulty: str) -> Question:
        """Generate a true/false question."""
        return Question(
            type="true_false",
            text=f"{topic} is an important concept in this subject.",
            correct_answer="True",
            points=1,
            explanation=f"This statement about {topic} is true.",
            difficulty=difficulty
        )
    
    def _generate_short_answer(self, topic: str, difficulty: str) -> Question:
        """Generate a short answer question."""
        return Question(
            type="short_answer",
            text=f"Explain the main concept of {topic} in your own words.",
            correct_answer=f"A brief explanation of {topic}",
            points=3,
            explanation=f"Students should demonstrate understanding of key concepts.",
            difficulty=difficulty
        )
    
    def _generate_essay(self, topic: str, difficulty: str) -> Question:
        """Generate an essay question."""
        return Question(
            type="essay",
            text=f"Discuss the significance of {topic} and provide examples.",
            correct_answer=f"A comprehensive essay discussing {topic}",
            points=10,
            explanation="Essays should be well-organized with supporting evidence.",
            difficulty=difficulty
        )
