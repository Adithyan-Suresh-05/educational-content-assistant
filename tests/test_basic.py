# Basic unit tests for Educational Content Assistant

import pytest
from educational_assistant.core import ContentAssistant
from educational_assistant.models.lesson_plan import LessonPlan
from educational_assistant.models.quiz import Quiz, Question


class TestContentAssistant:
    """Test the main ContentAssistant class"""
    
    def test_initialization(self):
        """Test that ContentAssistant initializes correctly"""
        assistant = ContentAssistant()
        assert assistant is not None
    
    def test_generate_lesson_plan(self):
        """Test basic lesson plan generation"""
        assistant = ContentAssistant()
        lesson = assistant.generate_lesson_plan(
            subject="Math",
            topic="Addition",
            grade_level="Grade 1"
        )
        assert isinstance(lesson, LessonPlan)
        assert lesson.subject == "Math"
        assert lesson.topic == "Addition"
    
    def test_create_quiz(self):
        """Test basic quiz creation"""
        assistant = ContentAssistant()
        quiz = assistant.create_quiz(
            topic="Science",
            num_questions=5
        )
        assert isinstance(quiz, Quiz)
        assert len(quiz.questions) > 0


class TestModels:
    """Test data models"""
    
    def test_lesson_plan_creation(self):
        """Test LessonPlan model"""
        lesson = LessonPlan(
            title="Test Lesson",
            subject="Math",
            topic="Fractions",
            grade_level="Grade 4"
        )
        assert lesson.title == "Test Lesson"
        assert lesson.subject == "Math"
    
    def test_question_creation(self):
        """Test Question model"""
        question = Question(
            question="What is 2+2?",
            question_type="multiple_choice",
            options=["3", "4", "5", "6"],
            correct_answer="4"
        )
        assert question.question == "What is 2+2?"
        assert question.correct_answer == "4"


if __name__ == "__main__":
    pytest.main([__file__])
