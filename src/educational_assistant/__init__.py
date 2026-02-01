"""
Educational Content Assistant - AI-powered educational content generation tool.

This package provides tools for generating lesson plans, quizzes, study guides,
and assignments with intelligent adaptation capabilities.
"""

from .core import ContentAssistant
from .models.lesson_plan import LessonPlan
from .models.quiz import Quiz, Question
from .models.study_guide import StudyGuide
from .models.assignment import Assignment
from .exceptions import (
    GenerationError,
    ValidationError,
    ExportError,
    ConfigurationError
)

__version__ = "1.0.0"
__author__ = "Adithyan Suresh"
__all__ = [
    "ContentAssistant",
    "LessonPlan",
    "Quiz",
    "Question",
    "StudyGuide",
    "Assignment",
    "GenerationError",
    "ValidationError",
    "ExportError",
    "ConfigurationError",
]
