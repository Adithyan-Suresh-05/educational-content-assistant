"""
Assignment Generator - creates assignments with rubrics.
"""

from typing import List, Optional, Dict, Any
from ..models.assignment import Assignment
from .base_generator import BaseGenerator
from ..exceptions import GenerationError


class AssignmentGenerator(BaseGenerator):
    """
    Generates assignments with grading rubrics.
    """
    
    def generate(
        self,
        subject: str,
        topic: str,
        assignment_type: str = "essay",
        difficulty: str = "intermediate",
        **kwargs
    ) -> Assignment:
        """
        Generate an assignment.
        
        Args:
            subject: Subject area
            topic: Assignment topic
            assignment_type: Type of assignment
            difficulty: Difficulty level
            **kwargs: Additional parameters
            
        Returns:
            Assignment object
        """
        params = {"subject": subject, "topic": topic, "assignment_type": assignment_type}
        self._validate_parameters(params, ["subject", "topic"])
        
        # Check cache
        cache_key = self._generate_cache_key(params)
        cached = self._get_from_cache(cache_key)
        if cached:
            return cached
        
        try:
            # Generate assignment content
            instructions = self._generate_instructions(subject, topic, assignment_type)
            requirements = self._generate_requirements(assignment_type, difficulty)
            rubric = self._generate_rubric(assignment_type)
            resources = self._suggest_resources(subject, topic)
            
            total_points = kwargs.get("total_points", 100)
            estimated_time = kwargs.get("estimated_time", self._estimate_time(assignment_type))
            
            assignment = Assignment(
                title=f"{subject}: {topic} {assignment_type.replace('_', ' ').title()}",
                subject=subject,
                topic=topic,
                assignment_type=assignment_type,
                instructions=instructions,
                requirements=requirements,
                rubric=rubric,
                total_points=total_points,
                estimated_time=estimated_time,
                resources=resources,
                submission_format=self._get_submission_format(assignment_type)
            )
            
            # Save to cache
            self._save_to_cache(cache_key, assignment)
            
            return assignment
            
        except Exception as e:
            raise GenerationError(f"Failed to generate assignment: {str(e)}")
    
    def _generate_instructions(self, subject: str, topic: str, assignment_type: str) -> str:
        """Generate assignment instructions."""
        instructions = {
            "essay": f"Write a comprehensive essay on {topic} in {subject}. Your essay should include an introduction, body paragraphs with supporting evidence, and a conclusion.",
            "project": f"Complete a project that demonstrates your understanding of {topic}. Your project should be creative, well-researched, and clearly presented.",
            "research": f"Conduct research on {topic} and present your findings in a well-organized report with citations.",
            "problem_set": f"Complete all problems related to {topic}. Show all your work and explain your reasoning.",
            "presentation": f"Create and deliver a presentation on {topic}. Include visual aids and be prepared to answer questions.",
            "lab_report": f"Conduct the {topic} experiment and write a comprehensive lab report following the scientific method."
        }
        return instructions.get(assignment_type, f"Complete an assignment on {topic}.")
    
    def _generate_requirements(self, assignment_type: str, difficulty: str) -> List[str]:
        """Generate assignment requirements."""
        base_requirements = {
            "essay": [
                "Minimum 1000 words",
                "Include thesis statement",
                "Use proper citations (MLA format)",
                "Proofread for grammar and spelling"
            ],
            "project": [
                "Include written component",
                "Create visual or physical demonstration",
                "Present findings clearly",
                "Use multiple sources"
            ],
            "research": [
                "Minimum 5 credible sources",
                "Properly formatted bibliography",
                "Original analysis and insights",
                "Clear organization"
            ],
            "problem_set": [
                "Show all work",
                "Explain reasoning for each answer",
                "Check answers for accuracy",
                "Use proper notation"
            ]
        }
        return base_requirements.get(assignment_type, ["Complete all parts", "Follow instructions carefully"])
    
    def _generate_rubric(self, assignment_type: str) -> Dict[str, Any]:
        """Generate grading rubric."""
        rubrics = {
            "essay": {
                "Content and Ideas (40 points)": "Clear thesis, well-developed arguments, strong evidence",
                "Organization (20 points)": "Logical structure, smooth transitions, clear paragraphs",
                "Language and Style (20 points)": "Appropriate tone, varied sentence structure, effective word choice",
                "Mechanics (20 points)": "Grammar, spelling, punctuation, citations"
            },
            "project": {
                "Research and Content (30 points)": "Thorough research, accurate information, depth of understanding",
                "Creativity and Presentation (30 points)": "Original approach, engaging presentation, visual appeal",
                "Completeness (25 points)": "All requirements met, thorough coverage of topic",
                "Quality and Effort (15 points)": "Professional quality, clear effort and care"
            },
            "problem_set": {
                "Accuracy (50 points)": "Correct answers, proper methods used",
                "Work Shown (30 points)": "Clear steps, logical progression",
                "Explanations (20 points)": "Clear reasoning, understanding demonstrated"
            }
        }
        
        return rubrics.get(assignment_type, {
            "Content (50 points)": "Quality and accuracy of content",
            "Presentation (30 points)": "Organization and clarity",
            "Mechanics (20 points)": "Technical quality"
        })
    
    def _suggest_resources(self, subject: str, topic: str) -> List[str]:
        """Suggest resources for the assignment."""
        return [
            f"Textbook chapters on {topic}",
            "School library databases",
            f"Reputable websites about {topic}",
            "Class notes and handouts"
        ]
    
    def _estimate_time(self, assignment_type: str) -> str:
        """Estimate time needed for assignment."""
        time_estimates = {
            "essay": "3-5 hours",
            "project": "1-2 weeks",
            "research": "2-3 weeks",
            "problem_set": "1-2 hours",
            "presentation": "5-8 hours",
            "lab_report": "2-4 hours"
        }
        return time_estimates.get(assignment_type, "3-5 hours")
    
    def _get_submission_format(self, assignment_type: str) -> str:
        """Get submission format for assignment type."""
        formats = {
            "essay": "PDF or Word document uploaded to the learning management system",
            "project": "Physical submission or digital portfolio with all components",
            "research": "PDF with properly formatted citations and bibliography",
            "problem_set": "Handwritten or typed, showing all work",
            "presentation": "Slides uploaded + in-class presentation",
            "lab_report": "Completed lab report template in PDF format"
        }
        return formats.get(assignment_type, "As specified by instructor")
