"""
Lesson Adapter - Smart Lesson Adaptation Engine (Creative Feature).

This is the unique/creative feature that adapts lessons to different learning levels.
"""

from typing import Dict, List, Optional, Any
from ..models.lesson_plan import LessonPlan
from copy import deepcopy


class LessonAdapter:
    """
    Smart Lesson Adaptation Engine - automatically creates differentiated
    versions of lessons for different learning levels.
    
    This is the creative/unique feature of the Educational Content Assistant.
    """
    
    def __init__(self, config: Dict[str, Any], ai_provider: Any):
        """
        Initialize the lesson adapter.
        
        Args:
            config: Configuration dictionary
            ai_provider: AI provider instance
        """
        self.config = config
        self.ai_provider = ai_provider
    
    def adapt_lesson(
        self,
        lesson: LessonPlan,
        target_level: str = "all",
        adaptations: Optional[List[str]] = None
    ) -> Dict[str, LessonPlan]:
        """
        Adapt a lesson to multiple difficulty levels.
        
        This creates three versions:
        - Below grade level (with extra support)
        - At grade level (original)
        - Above grade level (with enrichment)
        
        Args:
            lesson: Original lesson plan
            target_level: "below", "at", "above", or "all"
            adaptations: List of adaptation strategies to apply
            
        Returns:
            Dictionary of adapted lessons by level
        """
        adapted_lessons = {}
        
        if target_level in ["below", "all"]:
            adapted_lessons["below"] = self._adapt_below_level(lesson, adaptations)
        
        if target_level in ["at", "all"]:
            adapted_lessons["at"] = lesson
        
        if target_level in ["above", "all"]:
            adapted_lessons["above"] = self._adapt_above_level(lesson, adaptations)
        
        return adapted_lessons
    
    def _adapt_below_level(
        self,
        lesson: LessonPlan,
        adaptations: Optional[List[str]] = None
    ) -> LessonPlan:
        """
        Adapt lesson for below-grade-level students.
        
        Adds:
        - Simplified vocabulary
        - More scaffolding
        - Extra visual aids
        - Additional support materials
        - Reduced complexity
        """
        adapted = deepcopy(lesson)
        adapted.title = f"{lesson.title} (Modified - Extra Support)"
        
        # Simplify objectives
        adapted.objectives = [
            f"With support, {obj.lower()}" for obj in lesson.objectives
        ]
        
        # Add support materials
        adapted.materials.extend([
            "Visual vocabulary cards",
            "Graphic organizers",
            "Step-by-step guide",
            "Manipulatives for hands-on learning"
        ])
        
        # Add scaffolding to procedures
        for procedure in adapted.procedures:
            procedure["description"] = (
                f"**With Teacher Support:** {procedure['description']}\n"
                "- Break into smaller steps\n"
                "- Provide visual examples\n"
                "- Check understanding frequently"
            )
        
        # Enhanced differentiation
        adapted.differentiation.extend([
            "Provide sentence starters and templates",
            "Use think-pair-share for processing time",
            "Offer audio versions of written materials",
            "Allow extended time for activities",
            "Provide word banks and reference sheets"
        ])
        
        # Modified assessment
        adapted.assessment["modifications"] = (
            "Reduced question complexity, multiple choice options, "
            "visual supports, extended time"
        )
        
        # Simplified homework
        adapted.homework = (
            f"Modified assignment: {adapted.homework}\n"
            "- Fewer problems with more support\n"
            "- Visual aids provided\n"
            "- Parent helper guide included"
        )
        
        return adapted
    
    def _adapt_above_level(
        self,
        lesson: LessonPlan,
        adaptations: Optional[List[str]] = None
    ) -> LessonPlan:
        """
        Adapt lesson for above-grade-level students.
        
        Adds:
        - More challenging vocabulary
        - Extension activities
        - Independent research opportunities
        - Higher-order thinking questions
        - Cross-curricular connections
        """
        adapted = deepcopy(lesson)
        adapted.title = f"{lesson.title} (Enrichment)"
        
        # Enhanced objectives
        adapted.objectives.extend([
            f"Analyze and evaluate concepts related to {lesson.topic}",
            f"Create original applications of {lesson.topic}",
            f"Make connections between {lesson.topic} and real-world scenarios"
        ])
        
        # Add enrichment materials
        adapted.materials.extend([
            "Advanced reading materials",
            "Research resources",
            "Project supplies for extension activities"
        ])
        
        # Add challenge activities to procedures
        for procedure in adapted.procedures:
            procedure["description"] = (
                f"{procedure['description']}\n\n"
                "**Extension Challenge:**\n"
                f"- Apply {lesson.topic} to a real-world problem\n"
                "- Research advanced applications\n"
                "- Create an original project or presentation"
            )
        
        # Advanced differentiation
        adapted.differentiation.extend([
            "Independent research project option",
            "Leadership role in group activities",
            "Mentoring opportunities with peers",
            "Advanced texts and resources",
            "Open-ended creative projects"
        ])
        
        # Enhanced assessment
        adapted.assessment["enrichment"] = (
            "Higher-order thinking questions, creative projects, "
            "research presentations, peer teaching opportunities"
        )
        
        # Challenging homework
        adapted.homework = (
            f"Enrichment assignment: {adapted.homework}\n\n"
            "**Additional Challenge:**\n"
            f"- Research an advanced application of {lesson.topic}\n"
            "- Create a presentation or demonstration\n"
            "- Develop your own practice problems\n"
            "- Make interdisciplinary connections"
        )
        
        # Add vocabulary extensions
        adapted.vocabulary.extend([
            f"Advanced term 1 related to {lesson.topic}",
            f"Advanced term 2 related to {lesson.topic}"
        ])
        
        return adapted
    
    def generate_multi_sensory_alternatives(
        self,
        lesson: LessonPlan
    ) -> Dict[str, List[str]]:
        """
        Generate multi-sensory learning alternatives.
        
        Returns activities for:
        - Visual learners
        - Auditory learners
        - Kinesthetic learners
        - Reading/writing learners
        """
        return {
            "visual": [
                f"Create diagrams or mind maps about {lesson.topic}",
                "Watch educational videos with visual demonstrations",
                "Use color-coding to organize information",
                "Create infographics or posters"
            ],
            "auditory": [
                f"Discuss {lesson.topic} in small groups",
                "Listen to podcast or audio explanation",
                "Create a song or rhyme about key concepts",
                "Teach the concept to someone else verbally"
            ],
            "kinesthetic": [
                f"Build a model demonstrating {lesson.topic}",
                "Act out processes or concepts",
                "Use manipulatives and hands-on materials",
                "Take frequent movement breaks during learning"
            ],
            "reading_writing": [
                f"Write a summary of {lesson.topic}",
                "Create detailed notes and outlines",
                "Research and write a report",
                "Keep a learning journal"
            ]
        }
    
    def generate_formative_assessments(
        self,
        lesson: LessonPlan
    ) -> List[Dict[str, str]]:
        """
        Generate embedded formative assessment checkpoints.
        
        Returns quick checks throughout the lesson.
        """
        return [
            {
                "timing": "After warm-up",
                "method": "Quick poll or show of thumbs",
                "purpose": "Check prior knowledge activation"
            },
            {
                "timing": "Mid-lesson",
                "method": "Think-pair-share",
                "purpose": "Process new information"
            },
            {
                "timing": "After guided practice",
                "method": "Exit slip or quick quiz",
                "purpose": "Check for understanding"
            },
            {
                "timing": "End of lesson",
                "method": "Self-assessment checklist",
                "purpose": "Student reflection on learning"
            }
        ]
