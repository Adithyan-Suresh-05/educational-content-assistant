"""
Core ContentAssistant class - main entry point for the application.
"""

import os
import yaml
from typing import Dict, List, Optional, Any
from pathlib import Path

from .generators.lesson_plan_generator import LessonPlanGenerator
from .generators.quiz_generator import QuizGenerator
from .generators.study_guide_generator import StudyGuideGenerator
from .generators.assignment_generator import AssignmentGenerator
from .adapters.lesson_adapter import LessonAdapter
from .utils.config_loader import ConfigLoader
from .utils.cache_manager import CacheManager
from .providers.ai_provider_factory import AIProviderFactory
from .exceptions import ConfigurationError, ValidationError
from .models.lesson_plan import LessonPlan
from .models.quiz import Quiz
from .models.study_guide import StudyGuide
from .models.assignment import Assignment


class ContentAssistant:
    """
    Main orchestrator for educational content generation.
    
    This class provides the primary interface for generating various types
    of educational content including lesson plans, quizzes, study guides,
    and assignments.
    
    Args:
        config_path: Path to configuration file (optional)
        config: Configuration dictionary (optional)
        language: Default language for content generation
        cache_enabled: Enable/disable caching
        
    Example:
        >>> assistant = ContentAssistant()
        >>> lesson = assistant.generate_lesson_plan(
        ...     subject="Mathematics",
        ...     topic="Fractions",
        ...     grade_level="Grade 4"
        ... )
    """
    
    def __init__(
        self,
        config_path: Optional[str] = None,
        config: Optional[Dict[str, Any]] = None,
        language: str = "en",
        cache_enabled: bool = True
    ):
        """Initialize the Content Assistant with configuration."""
        # Load configuration
        self.config_loader = ConfigLoader()
        if config:
            self.config = config
        elif config_path:
            self.config = self.config_loader.load_from_file(config_path)
        else:
            self.config = self.config_loader.load_default_config()
        
        self.language = language
        self.cache_enabled = cache_enabled
        
        # Initialize AI provider
        self.ai_provider = AIProviderFactory.create(self.config)
        
        # Initialize cache
        if self.cache_enabled:
            self.cache = CacheManager(self.config)
        else:
            self.cache = None
        
        # Initialize generators
        self.lesson_plan_generator = LessonPlanGenerator(
            self.config, self.ai_provider, self.cache
        )
        self.quiz_generator = QuizGenerator(
            self.config, self.ai_provider, self.cache
        )
        self.study_guide_generator = StudyGuideGenerator(
            self.config, self.ai_provider, self.cache
        )
        self.assignment_generator = AssignmentGenerator(
            self.config, self.ai_provider, self.cache
        )
        
        # Initialize lesson adapter (creative feature)
        self.lesson_adapter = LessonAdapter(self.config, self.ai_provider)
    
    def generate_lesson_plan(
        self,
        subject: str,
        topic: str,
        grade_level: str,
        duration: str = "45 minutes",
        objectives: Optional[List[str]] = None,
        standards: Optional[List[str]] = None,
        **kwargs
    ) -> LessonPlan:
        """
        Generate a comprehensive lesson plan.
        
        Args:
            subject: Subject area (e.g., "Mathematics", "Science")
            topic: Specific topic for the lesson
            grade_level: Target grade level (e.g., "Grade 5")
            duration: Lesson duration (default: "45 minutes")
            objectives: Learning objectives (optional)
            standards: Educational standards (optional)
            **kwargs: Additional parameters
            
        Returns:
            LessonPlan object with all lesson components
            
        Raises:
            ValidationError: If required parameters are invalid
            GenerationError: If generation fails
        """
        return self.lesson_plan_generator.generate(
            subject=subject,
            topic=topic,
            grade_level=grade_level,
            duration=duration,
            objectives=objectives,
            standards=standards,
            **kwargs
        )
    
    def create_quiz(
        self,
        topic: str,
        question_types: Optional[List[str]] = None,
        num_questions: int = 10,
        difficulty: str = "intermediate",
        **kwargs
    ) -> Quiz:
        """
        Create a quiz or assessment.
        
        Args:
            topic: Quiz topic
            question_types: Types of questions to include
            num_questions: Number of questions to generate
            difficulty: Difficulty level ("beginner", "intermediate", "advanced")
            **kwargs: Additional parameters
            
        Returns:
            Quiz object with questions and metadata
        """
        if question_types is None:
            question_types = ["multiple_choice"]
        
        return self.quiz_generator.generate(
            topic=topic,
            question_types=question_types,
            num_questions=num_questions,
            difficulty=difficulty,
            **kwargs
        )
    
    def create_study_guide(
        self,
        subject: str,
        topic: str,
        include_diagrams: bool = True,
        include_practice_questions: bool = True,
        **kwargs
    ) -> StudyGuide:
        """
        Generate a comprehensive study guide.
        
        Args:
            subject: Subject area
            topic: Topic to cover
            include_diagrams: Include visual aids
            include_practice_questions: Include practice questions
            **kwargs: Additional parameters
            
        Returns:
            StudyGuide object with all study materials
        """
        return self.study_guide_generator.generate(
            subject=subject,
            topic=topic,
            include_diagrams=include_diagrams,
            include_practice_questions=include_practice_questions,
            **kwargs
        )
    
    def create_assignment(
        self,
        subject: str,
        topic: str,
        assignment_type: str = "essay",
        difficulty: str = "intermediate",
        **kwargs
    ) -> Assignment:
        """
        Generate an assignment with rubric.
        
        Args:
            subject: Subject area
            topic: Assignment topic
            assignment_type: Type of assignment ("essay", "project", etc.)
            difficulty: Difficulty level
            **kwargs: Additional parameters
            
        Returns:
            Assignment object with instructions and rubric
        """
        return self.assignment_generator.generate(
            subject=subject,
            topic=topic,
            assignment_type=assignment_type,
            difficulty=difficulty,
            **kwargs
        )
    
    def adapt_lesson(
        self,
        lesson: LessonPlan,
        target_level: str = "below",
        adaptations: Optional[List[str]] = None
    ) -> Dict[str, LessonPlan]:
        """
        Adapt a lesson to different difficulty levels (Creative Feature).
        
        This uses the Smart Lesson Adaptation Engine to create multiple
        versions of a lesson tailored to different learning needs.
        
        Args:
            lesson: Original lesson plan
            target_level: Target adaptation level
            adaptations: List of adaptation strategies
            
        Returns:
            Dictionary of adapted lesson plans
        """
        return self.lesson_adapter.adapt_lesson(
            lesson, target_level, adaptations
        )
    
    def test_connection(self) -> bool:
        """
        Test AI provider connection.
        
        Returns:
            True if connection is successful
        """
        try:
            return self.ai_provider.test_connection()
        except Exception as e:
            print(f"Connection test failed: {e}")
            return False
    
    def clear_cache(self):
        """Clear the content cache."""
        if self.cache:
            self.cache.clear()
