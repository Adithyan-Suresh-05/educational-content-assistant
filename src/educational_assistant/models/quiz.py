"""
Quiz and Question models.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Any, Dict
from datetime import datetime
import json


@dataclass
class Question:
    """
    Represents a single quiz question.
    
    Attributes:
        type: Question type (multiple_choice, true_false, short_answer, essay)
        text: Question text
        options: Answer options (for multiple choice)
        correct_answer: Correct answer
        points: Point value
        explanation: Answer explanation
        difficulty: Difficulty level
    """
    
    type: str
    text: str
    options: Optional[List[str]] = None
    correct_answer: Any = None
    points: int = 1
    explanation: Optional[str] = None
    difficulty: str = "intermediate"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert question to dictionary."""
        return {
            "type": self.type,
            "text": self.text,
            "options": self.options,
            "correct_answer": self.correct_answer,
            "points": self.points,
            "explanation": self.explanation,
            "difficulty": self.difficulty
        }
    
    def validate(self) -> bool:
        """Validate question data."""
        if not self.text:
            return False
        if self.type == "multiple_choice" and not self.options:
            return False
        return True


@dataclass
class Quiz:
    """
    Represents a complete quiz or assessment.
    
    Attributes:
        title: Quiz title
        topic: Quiz topic
        questions: List of questions
        total_points: Total point value
        estimated_time: Estimated completion time
        instructions: Quiz instructions
        answer_key: Answer key with explanations
        created_at: Creation timestamp
    """
    
    title: str
    topic: str
    questions: List[Question] = field(default_factory=list)
    total_points: int = 0
    estimated_time: Optional[str] = None
    instructions: Optional[str] = None
    answer_key: Optional[Dict[str, Any]] = None
    difficulty: str = "intermediate"
    created_at: datetime = field(default_factory=datetime.now)
    
    def add_question(self, question: Question):
        """Add a question to the quiz."""
        self.questions.append(question)
        self.total_points += question.points
    
    def remove_question(self, index: int):
        """Remove a question by index."""
        if 0 <= index < len(self.questions):
            removed = self.questions.pop(index)
            self.total_points -= removed.points
    
    def shuffle_questions(self):
        """Randomize question order."""
        import random
        random.shuffle(self.questions)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert quiz to dictionary."""
        return {
            "title": self.title,
            "topic": self.topic,
            "questions": [q.to_dict() for q in self.questions],
            "total_points": self.total_points,
            "estimated_time": self.estimated_time,
            "instructions": self.instructions,
            "answer_key": self.answer_key,
            "difficulty": self.difficulty,
            "created_at": self.created_at.isoformat()
        }
    
    def to_json(self) -> str:
        """Convert quiz to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    def save(self, filepath: str):
        """Save quiz to file."""
        from pathlib import Path
        
        file_ext = Path(filepath).suffix.lower()
        
        if file_ext == ".json":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_json())
        elif file_ext == ".md":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
    
    def to_markdown(self, include_answers: bool = False) -> str:
        """Convert quiz to Markdown format."""
        md = f"# {self.title}\n\n"
        md += f"**Topic:** {self.topic}  \n"
        md += f"**Total Points:** {self.total_points}  \n"
        if self.estimated_time:
            md += f"**Estimated Time:** {self.estimated_time}  \n"
        md += "\n"
        
        if self.instructions:
            md += f"## Instructions\n\n{self.instructions}\n\n"
        
        md += "## Questions\n\n"
        
        for i, question in enumerate(self.questions, 1):
            md += f"### Question {i} ({question.points} point{'s' if question.points > 1 else ''})\n\n"
            md += f"{question.text}\n\n"
            
            if question.type == "multiple_choice" and question.options:
                for j, option in enumerate(question.options):
                    letter = chr(65 + j)  # A, B, C, D...
                    md += f"{letter}. {option}\n"
                md += "\n"
            elif question.type == "true_false":
                md += "- [ ] True\n"
                md += "- [ ] False\n\n"
            elif question.type == "short_answer":
                md += "_" * 50 + "\n\n"
            elif question.type == "essay":
                md += "\n" + "_" * 50 + "\n" * 5
            
            if include_answers and question.correct_answer:
                md += f"\n**Answer:** {question.correct_answer}\n"
                if question.explanation:
                    md += f"\n**Explanation:** {question.explanation}\n"
            
            md += "\n"
        
        return md
    
    def get_answer_key(self) -> str:
        """Generate answer key."""
        return self.to_markdown(include_answers=True)
    
    def export(self, filepath: str, format: str = "markdown"):
        """Export quiz to specified format."""
        if format == "json":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_json())
        elif format == "markdown":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def export_pdf(self, filepath: str):
        """Export quiz to PDF format."""
        raise NotImplementedError("PDF export requires reportlab library")
