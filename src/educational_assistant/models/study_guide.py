"""
StudyGuide model.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime
import json


@dataclass
class StudyGuide:
    """
    Represents a comprehensive study guide.
    
    Attributes:
        title: Study guide title
        subject: Subject area
        topic: Main topic
        key_concepts: Main concepts covered
        detailed_notes: Detailed explanations
        vocabulary: Key terms and definitions
        practice_questions: Practice questions
        diagrams: Visual aids descriptions
        summary: Topic summary
        resources: Additional resources
        created_at: Creation timestamp
    """
    
    title: str
    subject: str
    topic: str
    key_concepts: List[str] = field(default_factory=list)
    detailed_notes: Dict[str, str] = field(default_factory=dict)
    vocabulary: Dict[str, str] = field(default_factory=dict)
    practice_questions: List[Dict[str, Any]] = field(default_factory=list)
    diagrams: List[str] = field(default_factory=list)
    summary: Optional[str] = None
    resources: List[str] = field(default_factory=list)
    tips: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert study guide to dictionary."""
        return {
            "title": self.title,
            "subject": self.subject,
            "topic": self.topic,
            "key_concepts": self.key_concepts,
            "detailed_notes": self.detailed_notes,
            "vocabulary": self.vocabulary,
            "practice_questions": self.practice_questions,
            "diagrams": self.diagrams,
            "summary": self.summary,
            "resources": self.resources,
            "tips": self.tips,
            "created_at": self.created_at.isoformat()
        }
    
    def to_json(self) -> str:
        """Convert study guide to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    def save(self, filepath: str):
        """Save study guide to file."""
        from pathlib import Path
        
        file_ext = Path(filepath).suffix.lower()
        
        if file_ext == ".json":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_json())
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
    
    def to_markdown(self) -> str:
        """Convert study guide to Markdown format."""
        md = f"# {self.title}\n\n"
        md += f"**Subject:** {self.subject}  \n"
        md += f"**Topic:** {self.topic}  \n\n"
        
        if self.key_concepts:
            md += "## Key Concepts\n\n"
            for concept in self.key_concepts:
                md += f"- {concept}\n"
            md += "\n"
        
        if self.detailed_notes:
            md += "## Detailed Notes\n\n"
            for heading, content in self.detailed_notes.items():
                md += f"### {heading}\n\n{content}\n\n"
        
        if self.vocabulary:
            md += "## Vocabulary\n\n"
            for term, definition in self.vocabulary.items():
                md += f"**{term}:** {definition}\n\n"
        
        if self.diagrams:
            md += "## Visual Aids\n\n"
            for diagram in self.diagrams:
                md += f"- {diagram}\n"
            md += "\n"
        
        if self.tips:
            md += "## Study Tips\n\n"
            for tip in self.tips:
                md += f"- {tip}\n"
            md += "\n"
        
        if self.practice_questions:
            md += "## Practice Questions\n\n"
            for i, q in enumerate(self.practice_questions, 1):
                md += f"{i}. {q.get('question', '')}\n"
                if q.get('answer'):
                    md += f"   *Answer: {q['answer']}*\n"
                md += "\n"
        
        if self.summary:
            md += "## Summary\n\n"
            md += f"{self.summary}\n\n"
        
        if self.resources:
            md += "## Additional Resources\n\n"
            for resource in self.resources:
                md += f"- {resource}\n"
            md += "\n"
        
        return md


@dataclass
class Assignment:
    """
    Represents an assignment with rubric.
    
    Attributes:
        title: Assignment title
        subject: Subject area
        topic: Assignment topic
        assignment_type: Type of assignment
        instructions: Detailed instructions
        requirements: List of requirements
        rubric: Grading rubric
        total_points: Total point value
        estimated_time: Estimated completion time
        resources: Required resources
        due_date: Due date (optional)
        created_at: Creation timestamp
    """
    
    title: str
    subject: str
    topic: str
    assignment_type: str
    instructions: str
    requirements: List[str] = field(default_factory=list)
    rubric: Dict[str, Any] = field(default_factory=dict)
    total_points: int = 100
    estimated_time: Optional[str] = None
    resources: List[str] = field(default_factory=list)
    submission_format: Optional[str] = None
    due_date: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert assignment to dictionary."""
        return {
            "title": self.title,
            "subject": self.subject,
            "topic": self.topic,
            "assignment_type": self.assignment_type,
            "instructions": self.instructions,
            "requirements": self.requirements,
            "rubric": self.rubric,
            "total_points": self.total_points,
            "estimated_time": self.estimated_time,
            "resources": self.resources,
            "submission_format": self.submission_format,
            "due_date": self.due_date,
            "created_at": self.created_at.isoformat()
        }
    
    def to_json(self) -> str:
        """Convert assignment to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    def save(self, filepath: str):
        """Save assignment to file."""
        from pathlib import Path
        
        file_ext = Path(filepath).suffix.lower()
        
        if file_ext == ".json":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_json())
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
    
    def to_markdown(self) -> str:
        """Convert assignment to Markdown format."""
        md = f"# {self.title}\n\n"
        md += f"**Subject:** {self.subject}  \n"
        md += f"**Topic:** {self.topic}  \n"
        md += f"**Type:** {self.assignment_type}  \n"
        md += f"**Total Points:** {self.total_points}  \n"
        if self.estimated_time:
            md += f"**Estimated Time:** {self.estimated_time}  \n"
        if self.due_date:
            md += f"**Due Date:** {self.due_date}  \n"
        md += "\n"
        
        md += "## Instructions\n\n"
        md += f"{self.instructions}\n\n"
        
        if self.requirements:
            md += "## Requirements\n\n"
            for req in self.requirements:
                md += f"- {req}\n"
            md += "\n"
        
        if self.resources:
            md += "## Required Resources\n\n"
            for resource in self.resources:
                md += f"- {resource}\n"
            md += "\n"
        
        if self.submission_format:
            md += "## Submission Format\n\n"
            md += f"{self.submission_format}\n\n"
        
        if self.rubric:
            md += "## Grading Rubric\n\n"
            for criterion, details in self.rubric.items():
                md += f"### {criterion}\n\n"
                if isinstance(details, dict):
                    for key, value in details.items():
                        md += f"**{key}:** {value}  \n"
                else:
                    md += f"{details}\n"
                md += "\n"
        
        return md
    
    def get_rubric(self) -> Dict[str, Any]:
        """Get the grading rubric."""
        return self.rubric
    
    def export(self, filepath: str):
        """Export assignment to file."""
        self.save(filepath)
