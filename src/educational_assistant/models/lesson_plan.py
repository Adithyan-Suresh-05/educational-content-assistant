"""
LessonPlan model - represents a complete lesson plan.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any
from datetime import datetime
import json


@dataclass
class LessonPlan:
    """
    Represents a comprehensive lesson plan.
    
    Attributes:
        title: Lesson title
        subject: Subject area
        topic: Specific topic
        grade_level: Target grade level
        duration: Lesson duration
        objectives: Learning objectives
        materials: Required materials
        procedures: Step-by-step procedures
        assessment: Assessment methods
        differentiation: Differentiation strategies
        standards: Educational standards
        homework: Homework assignment
        created_at: Creation timestamp
    """
    
    title: str
    subject: str
    topic: str
    grade_level: str
    duration: str
    objectives: List[str] = field(default_factory=list)
    materials: List[str] = field(default_factory=list)
    procedures: List[Dict[str, str]] = field(default_factory=list)
    assessment: Dict[str, Any] = field(default_factory=dict)
    differentiation: List[str] = field(default_factory=list)
    standards: List[str] = field(default_factory=list)
    homework: Optional[str] = None
    vocabulary: List[str] = field(default_factory=list)
    warmup: Optional[str] = None
    closure: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.now)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert lesson plan to dictionary."""
        return {
            "title": self.title,
            "subject": self.subject,
            "topic": self.topic,
            "grade_level": self.grade_level,
            "duration": self.duration,
            "objectives": self.objectives,
            "materials": self.materials,
            "procedures": self.procedures,
            "assessment": self.assessment,
            "differentiation": self.differentiation,
            "standards": self.standards,
            "homework": self.homework,
            "vocabulary": self.vocabulary,
            "warmup": self.warmup,
            "closure": self.closure,
            "created_at": self.created_at.isoformat()
        }
    
    def to_json(self) -> str:
        """Convert lesson plan to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    def save(self, filepath: str):
        """
        Save lesson plan to file.
        
        Args:
            filepath: Path to save the lesson plan
        """
        from pathlib import Path
        
        file_ext = Path(filepath).suffix.lower()
        
        if file_ext == ".json":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_json())
        elif file_ext == ".md":
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
        else:
            # Default to markdown
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(self.to_markdown())
    
    def to_markdown(self) -> str:
        """Convert lesson plan to Markdown format."""
        md = f"# {self.title}\n\n"
        md += f"**Subject:** {self.subject}  \n"
        md += f"**Topic:** {self.topic}  \n"
        md += f"**Grade Level:** {self.grade_level}  \n"
        md += f"**Duration:** {self.duration}  \n\n"
        
        if self.standards:
            md += "## Standards\n\n"
            for standard in self.standards:
                md += f"- {standard}\n"
            md += "\n"
        
        if self.objectives:
            md += "## Learning Objectives\n\n"
            for obj in self.objectives:
                md += f"- {obj}\n"
            md += "\n"
        
        if self.materials:
            md += "## Materials Needed\n\n"
            for material in self.materials:
                md += f"- {material}\n"
            md += "\n"
        
        if self.vocabulary:
            md += "## Key Vocabulary\n\n"
            for term in self.vocabulary:
                md += f"- {term}\n"
            md += "\n"
        
        if self.warmup:
            md += "## Warm-Up Activity\n\n"
            md += f"{self.warmup}\n\n"
        
        if self.procedures:
            md += "## Lesson Procedures\n\n"
            for i, step in enumerate(self.procedures, 1):
                md += f"### Step {i}: {step.get('title', 'Activity')}\n\n"
                md += f"{step.get('description', '')}\n"
                if step.get('duration'):
                    md += f"\n*Duration: {step.get('duration')}*\n"
                md += "\n"
        
        if self.assessment:
            md += "## Assessment\n\n"
            for key, value in self.assessment.items():
                md += f"**{key.replace('_', ' ').title()}:** {value}\n\n"
        
        if self.differentiation:
            md += "## Differentiation\n\n"
            for diff in self.differentiation:
                md += f"- {diff}\n"
            md += "\n"
        
        if self.closure:
            md += "## Closure\n\n"
            md += f"{self.closure}\n\n"
        
        if self.homework:
            md += "## Homework\n\n"
            md += f"{self.homework}\n\n"
        
        return md
    
    def export_pdf(self, filepath: str):
        """Export lesson plan to PDF format."""
        # This would require reportlab - simplified version
        raise NotImplementedError("PDF export requires reportlab library")
    
    def export_html(self, filepath: str):
        """Export lesson plan to HTML format."""
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>{self.title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #2c3e50; }}
        h2 {{ color: #34495e; margin-top: 30px; }}
        .meta {{ color: #7f8c8d; }}
        ul {{ line-height: 1.6; }}
    </style>
</head>
<body>
    <h1>{self.title}</h1>
    <div class="meta">
        <p><strong>Subject:</strong> {self.subject}</p>
        <p><strong>Topic:</strong> {self.topic}</p>
        <p><strong>Grade Level:</strong> {self.grade_level}</p>
        <p><strong>Duration:</strong> {self.duration}</p>
    </div>
"""
        
        if self.objectives:
            html += "    <h2>Learning Objectives</h2>\n    <ul>\n"
            for obj in self.objectives:
                html += f"        <li>{obj}</li>\n"
            html += "    </ul>\n"
        
        html += """</body>
</html>"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
