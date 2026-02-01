"""
Mock AI Provider - for development and testing.
"""

from typing import Dict, Any


class MockProvider:
    """
    Mock AI provider that returns template responses.
    Useful for development and testing without API keys.
    """
    
    def __init__(self):
        """Initialize mock provider."""
        pass
    
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate a mock response.
        
        Args:
            prompt: The prompt (unused in mock)
            **kwargs: Additional parameters (unused in mock)
            
        Returns:
            Template response
        """
        # Return a structured response that parsers can work with
        return """
## Learning Objectives
- Understand the main concepts
- Apply knowledge to real-world scenarios
- Demonstrate mastery through practice

## Materials Needed
- Whiteboard and markers
- Student worksheets
- Visual aids
- Technology (computer/tablet)

## Key Vocabulary
- Term 1: Definition of first important term
- Term 2: Definition of second important term
- Term 3: Definition of third important term

## Warm-Up
Review previous lesson content and introduce today's topic with an engaging question or activity.

## Procedures
### Introduction (5 minutes)
Introduce the topic and activate prior knowledge through discussion or quick activity.

### Direct Instruction (15 minutes)
Present new material with clear explanations, examples, and demonstrations.

### Guided Practice (15 minutes)
Work through problems or activities together as a class, providing support and feedback.

### Independent Practice (10 minutes)
Students work independently or in small groups to apply what they've learned.

## Assessment
- Formative: Observe student participation and check for understanding throughout the lesson
- Summative: Exit ticket or homework assignment to assess mastery
- Criteria: Students demonstrate understanding of learning objectives

## Differentiation
- Provide visual aids for visual learners
- Include hands-on activities for kinesthetic learners
- Offer additional support for struggling students
- Provide enrichment activities for advanced students

## Closure
Summarize key points from the lesson and preview what's coming next.

## Homework
Practice worksheet or reading assignment to reinforce today's learning.

## Standards
- Common Core or state standards aligned with this lesson
- Additional relevant educational standards
"""
    
    def test_connection(self) -> bool:
        """Test connection (always succeeds for mock)."""
        return True
