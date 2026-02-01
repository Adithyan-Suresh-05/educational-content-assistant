"""
Lesson Plan Generator - creates comprehensive lesson plans.
"""

from typing import List, Optional, Dict, Any
from ..models.lesson_plan import LessonPlan
from .base_generator import BaseGenerator
from ..exceptions import GenerationError


class LessonPlanGenerator(BaseGenerator):
    """
    Generates comprehensive, standards-aligned lesson plans.
    """
    
    def generate(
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
        Generate a complete lesson plan.
        
        Args:
            subject: Subject area
            topic: Lesson topic
            grade_level: Target grade level
            duration: Lesson duration
            objectives: Learning objectives
            standards: Educational standards
            **kwargs: Additional parameters
            
        Returns:
            LessonPlan object
        """
        # Validate required parameters
        params = {
            "subject": subject,
            "topic": topic,
            "grade_level": grade_level
        }
        self._validate_parameters(params, ["subject", "topic", "grade_level"])
        
        # Check cache
        cache_key = self._generate_cache_key(params)
        cached = self._get_from_cache(cache_key)
        if cached:
            return cached
        
        # Build prompt for AI
        prompt = self._build_lesson_plan_prompt(
            subject, topic, grade_level, duration, objectives, standards, **kwargs
        )
        
        try:
            # Generate content with AI
            response = self._call_ai_provider(prompt)
            
            # Parse response into LessonPlan object
            lesson = self._parse_lesson_plan(response, subject, topic, grade_level, duration)
            
            # Save to cache
            self._save_to_cache(cache_key, lesson)
            
            return lesson
            
        except Exception as e:
            raise GenerationError(f"Failed to generate lesson plan: {str(e)}")
    
    def _build_lesson_plan_prompt(
        self,
        subject: str,
        topic: str,
        grade_level: str,
        duration: str,
        objectives: Optional[List[str]],
        standards: Optional[List[str]],
        **kwargs
    ) -> str:
        """Build the prompt for lesson plan generation."""
        prompt = f"""Create a comprehensive lesson plan for the following:

Subject: {subject}
Topic: {topic}
Grade Level: {grade_level}
Duration: {duration}

Please include:
1. Clear learning objectives
2. List of required materials
3. Step-by-step procedures with timing
4. Assessment methods
5. Differentiation strategies
6. Warm-up activity
7. Closure activity
8. Homework assignment
9. Key vocabulary

"""
        if objectives:
            prompt += f"\nLearning Objectives:\n"
            for obj in objectives:
                prompt += f"- {obj}\n"
        
        if standards:
            prompt += f"\nEducational Standards:\n"
            for std in standards:
                prompt += f"- {std}\n"
        
        prompt += "\nProvide a detailed, engaging lesson plan that follows best educational practices."
        
        return prompt
    
    def _parse_lesson_plan(
        self,
        response: str,
        subject: str,
        topic: str,
        grade_level: str,
        duration: str
    ) -> LessonPlan:
        """Parse AI response into a LessonPlan object."""
        # Simple parsing - in production would use more sophisticated parsing
        
        title = f"{subject}: {topic}"
        
        # Extract sections from response
        objectives = self._extract_list_section(response, "objectives", "learning objectives")
        materials = self._extract_list_section(response, "materials", "materials needed")
        vocabulary = self._extract_list_section(response, "vocabulary", "key vocabulary")
        differentiation = self._extract_list_section(response, "differentiation")
        standards = self._extract_list_section(response, "standards")
        
        # Extract text sections
        warmup = self._extract_text_section(response, "warm-up", "warmup")
        closure = self._extract_text_section(response, "closure")
        homework = self._extract_text_section(response, "homework")
        
        # Create procedure steps
        procedures = [
            {
                "title": "Introduction",
                "description": "Introduce the topic and activate prior knowledge",
                "duration": "5 minutes"
            },
            {
                "title": "Direct Instruction",
                "description": "Present new material with examples and demonstrations",
                "duration": "15 minutes"
            },
            {
                "title": "Guided Practice",
                "description": "Work through problems together as a class",
                "duration": "15 minutes"
            },
            {
                "title": "Independent Practice",
                "description": "Students work independently or in small groups",
                "duration": "10 minutes"
            }
        ]
        
        assessment = {
            "formative": "Observe student participation and check for understanding throughout",
            "summative": "Exit ticket or homework assignment",
            "criteria": "Mastery of learning objectives"
        }
        
        return LessonPlan(
            title=title,
            subject=subject,
            topic=topic,
            grade_level=grade_level,
            duration=duration,
            objectives=objectives or [f"Students will understand {topic}"],
            materials=materials or ["Whiteboard", "Markers", "Student worksheets"],
            procedures=procedures,
            assessment=assessment,
            differentiation=differentiation or ["Visual aids for visual learners", "Hands-on activities"],
            standards=standards or [],
            homework=homework or "Practice worksheet on today's lesson",
            vocabulary=vocabulary or [],
            warmup=warmup or "Review previous lesson and introduce today's topic",
            closure=closure or "Summarize key points and preview next lesson"
        )
    
    def _extract_list_section(self, text: str, *keywords) -> List[str]:
        """Extract a list section from response text."""
        # Simple extraction - would be more sophisticated in production
        items = []
        lines = text.split('\n')
        in_section = False
        
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in keywords):
                in_section = True
                continue
            
            if in_section:
                if line.strip().startswith(('-', '*', '•', '1.', '2.', '3.')):
                    item = line.strip().lstrip('-*•').lstrip()
                    # Remove leading numbers
                    if item and item[0].isdigit():
                        item = '.'.join(item.split('.')[1:]).strip()
                    if item:
                        items.append(item)
                elif line.strip() and not line[0].isspace():
                    # New section started
                    if items:
                        break
        
        return items
    
    def _extract_text_section(self, text: str, *keywords) -> Optional[str]:
        """Extract a text section from response."""
        lines = text.split('\n')
        in_section = False
        section_text = []
        
        for line in lines:
            line_lower = line.lower()
            if any(keyword in line_lower for keyword in keywords):
                in_section = True
                continue
            
            if in_section:
                if line.strip() and not line.strip().startswith('#'):
                    section_text.append(line.strip())
                elif section_text and line.strip().startswith('#'):
                    break
        
        return ' '.join(section_text) if section_text else None
