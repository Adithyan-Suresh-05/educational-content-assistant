# User Guide

Complete guide to using the Educational Content Assistant effectively.

## Table of Contents

1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [Core Features](#core-features)
4. [Advanced Usage](#advanced-usage)
5. [Best Practices](#best-practices)
6. [Tips & Tricks](#tips--tricks)
7. [Troubleshooting](#troubleshooting)

## Introduction

The Educational Content Assistant is designed to help educators create high-quality educational materials quickly and efficiently. Whether you're preparing lesson plans, creating assessments, or developing study guides, this tool streamlines the content creation process.

### Who Is This For?

- **Teachers**: Create lesson plans, quizzes, and assignments
- **Curriculum Developers**: Design comprehensive educational programs
- **Tutors**: Generate practice materials and study guides
- **Content Creators**: Develop educational content for online platforms
- **Students**: Create study materials and self-assessments

## Getting Started

### Initial Setup

1. **Install the software** (see [Installation Guide](installation.md))
2. **Configure your preferences** (see [Configuration Guide](configuration.md))
3. **Run your first generation** (see [Quick Start](quickstart.md))

### Understanding the Interface

#### Python API
The programmatic interface for Python developers:
```python
from educational_assistant import ContentAssistant
assistant = ContentAssistant()
```

#### Command Line Interface
Terminal-based interface for quick operations:
```bash
python main.py generate --type lesson --subject "Math"
```

#### Interactive Mode
Step-by-step guided interface:
```bash
python main.py interactive
```

## Core Features

### 1. Lesson Plan Generation

Create comprehensive lesson plans with all necessary components.

#### Basic Lesson Plan

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

lesson = assistant.generate_lesson_plan(
    subject="Science",
    topic="States of Matter",
    grade_level="Grade 4",
    duration="45 minutes"
)

print(lesson)
```

#### Detailed Lesson Plan

```python
lesson = assistant.generate_lesson_plan(
    subject="Mathematics",
    topic="Adding Fractions with Unlike Denominators",
    grade_level="Grade 5",
    duration="60 minutes",
    
    # Learning objectives
    objectives=[
        "Find common denominators",
        "Add fractions with unlike denominators",
        "Simplify fraction results"
    ],
    
    # Standards alignment
    standards=["CCSS.MATH.CONTENT.5.NF.A.1"],
    
    # Required materials
    materials=[
        "Fraction bars",
        "Whiteboard",
        "Student worksheets",
        "Interactive math software"
    ],
    
    # Differentiation strategies
    differentiation=[
        "visual",      # Visual learners
        "kinesthetic", # Hands-on activities
        "advanced"     # Advanced students
    ],
    
    # Technology integration
    technology=[
        "tablets",
        "interactive_board",
        "math_apps"
    ]
)

# Save to different formats
lesson.save("fractions_lesson.md")
lesson.export_pdf("fractions_lesson.pdf")
lesson.export_html("fractions_lesson.html")
```

#### Lesson Plan Components

Every lesson plan includes:

- **Title and Metadata**: Subject, topic, grade level, duration
- **Learning Objectives**: Clear, measurable objectives
- **Standards Alignment**: Educational standards (Common Core, state standards)
- **Materials List**: Required resources
- **Anticipatory Set**: Hook/warm-up activity
- **Direct Instruction**: Main teaching content
- **Guided Practice**: Supervised student practice
- **Independent Practice**: Individual student work
- **Closure**: Summary and review
- **Assessment**: How learning will be measured
- **Differentiation**: Strategies for diverse learners
- **Homework**: Optional take-home assignment
- **Extensions**: Advanced activities

### 2. Quiz and Assessment Creation

Generate various types of assessments tailored to your needs.

#### Multiple Choice Quiz

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

quiz = assistant.create_quiz(
    topic="American Revolution",
    question_types=["multiple_choice"],
    num_questions=20,
    difficulty="intermediate",
    include_answers=True
)

# Export with answer key
quiz.export_pdf("revolution_quiz.pdf")
quiz.export_pdf("revolution_answer_key.pdf", answers_only=True)
```

#### Mixed Question Types

```python
quiz = assistant.create_quiz(
    topic="Photosynthesis",
    question_types=[
        "multiple_choice",  # 10 questions
        "true_false",       # 5 questions
        "short_answer",     # 3 questions
        "essay"            # 2 questions
    ],
    num_questions=20,
    difficulty="intermediate",
    
    # Specify points per question type
    points={
        "multiple_choice": 2,
        "true_false": 1,
        "short_answer": 5,
        "essay": 10
    },
    
    # Add instructions
    instructions="Answer all questions. Show your work for calculations.",
    
    # Context for better questions
    context="Students have completed the photosynthesis unit",
    
    # Time limit
    time_limit="45 minutes"
)
```

#### Quiz Customization

```python
# Create base quiz
quiz = assistant.create_quiz(
    topic="Spanish Vocabulary - Food",
    num_questions=15,
    difficulty="beginner"
)

# Customize individual questions
quiz.questions[0].points = 5  # Make first question worth more
quiz.add_question(custom_question)  # Add custom question
quiz.remove_question(5)  # Remove question at index 5
quiz.shuffle_questions()  # Randomize order

# Export in various formats
quiz.export("quiz.json")      # JSON format
quiz.export("quiz.docx")      # Word document
quiz.export_pdf("quiz.pdf")   # PDF format
```

### 3. Study Guide Creation

Generate comprehensive study materials for students.

#### Basic Study Guide

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

study_guide = assistant.create_study_guide(
    subject="Biology",
    topic="Cell Structure and Function",
    include_diagrams=True,
    include_practice_questions=True
)

study_guide.save("cell_study_guide.pdf")
```

#### Comprehensive Study Guide

```python
study_guide = assistant.create_study_guide(
    subject="World History",
    topic="Ancient Civilizations",
    
    # Specific subtopics to cover
    subtopics=[
        "Mesopotamia",
        "Ancient Egypt",
        "Ancient Greece",
        "Roman Empire"
    ],
    
    # Depth of coverage
    depth="comprehensive",  # "overview", "standard", "comprehensive"
    
    # Format style
    format="outline",  # "outline", "detailed", "visual"
    
    # Components to include
    include_diagrams=True,
    include_practice_questions=True,
    include_key_terms=True,
    include_summary=True,
    include_timeline=True,
    
    # Number of practice questions
    num_practice_questions=15,
    
    # Additional features
    grade_level="Grade 10",
    difficulty="intermediate"
)
```

#### Study Guide Features

- **Key Concepts**: Main ideas and themes
- **Detailed Explanations**: In-depth content coverage
- **Visual Aids**: Diagrams, charts, and illustrations
- **Vocabulary**: Important terms and definitions
- **Practice Questions**: Self-assessment questions
- **Summaries**: Quick review sections
- **Tips and Mnemonics**: Memory aids
- **Additional Resources**: Further reading suggestions

### 4. Assignment Generation

Create engaging assignments with clear instructions and rubrics.

#### Essay Assignment

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

assignment = assistant.create_assignment(
    subject="English Literature",
    topic="Themes in To Kill a Mockingbird",
    assignment_type="essay",
    difficulty="advanced",
    
    # Time estimate
    estimated_time="5-7 hours",
    
    # Total points
    total_points=100,
    
    # Specific requirements
    requirements=[
        "1500-2000 words",
        "MLA format",
        "Minimum 3 textual citations per page",
        "Include bibliography",
        "Focus on two major themes"
    ],
    
    # Generate rubric
    rubric=True,
    rubric_criteria=[
        "Thesis and Argument (30 points)",
        "Evidence and Analysis (30 points)",
        "Organization (20 points)",
        "Writing Quality (15 points)",
        "Format and Citations (5 points)"
    ]
)

# View assignment details
print(assignment.instructions)
print(assignment.rubric)

# Export
assignment.export("mockingbird_essay.pdf")
```

#### Project Assignment

```python
assignment = assistant.create_assignment(
    subject="Science",
    topic="Renewable Energy Research Project",
    assignment_type="project",
    difficulty="intermediate",
    
    estimated_time="2 weeks",
    total_points=150,
    
    requirements=[
        "Research one renewable energy source",
        "Create visual presentation (poster or slides)",
        "Write 3-page report",
        "Include cost-benefit analysis",
        "Present findings to class (10 minutes)"
    ],
    
    # Deliverables
    submission_format="Report (PDF) + Presentation (PPT/Poster)",
    
    # Resources
    resources=[
        "School library databases",
        "Energy.gov website",
        "Scientific journals",
        "Interview with expert (optional)"
    ],
    
    rubric=True
)
```

#### Problem Set

```python
assignment = assistant.create_assignment(
    subject="Mathematics",
    topic="Calculus - Derivatives",
    assignment_type="problem_set",
    difficulty="advanced",
    
    # Problem specifications
    num_problems=20,
    problem_types=[
        "basic_derivatives",
        "chain_rule",
        "product_rule",
        "applications"
    ],
    
    requirements=[
        "Show all work",
        "Box final answers",
        "Include units where applicable"
    ],
    
    estimated_time="2 hours",
    
    # Include solutions
    include_solutions=True,
    
    rubric=True
)
```

## Advanced Usage

### Custom Templates

Create reusable templates for consistent content generation.

```python
from educational_assistant import ContentAssistant, TemplateManager

# Load template manager
template_manager = TemplateManager()

# Create custom template
my_template = {
    "name": "stem_lesson_template",
    "type": "lesson_plan",
    "structure": {
        "include_safety_procedures": True,
        "include_lab_procedures": True,
        "include_hypothesis_section": True,
        "assessment_type": "lab_report"
    },
    "style": "hands_on_inquiry"
}

# Save template
template_manager.save_template(my_template, "stem_template.yaml")

# Use template
assistant = ContentAssistant()
lesson = assistant.generate_lesson_plan(
    subject="Chemistry",
    topic="Acid-Base Reactions",
    template="stem_lesson_template"
)
```

### Batch Processing

Generate multiple content items at once.

```python
from educational_assistant import ContentAssistant, BatchProcessor

assistant = ContentAssistant()
processor = BatchProcessor(assistant)

# Generate multiple lessons
topics = [
    "Addition",
    "Subtraction",
    "Multiplication",
    "Division"
]

lessons = processor.generate_lessons(
    subject="Mathematics",
    topics=topics,
    grade_level="Grade 3",
    duration="45 minutes"
)

# Save all lessons
for lesson in lessons:
    lesson.save(f"{lesson.topic}_lesson.pdf")
```

### Content Enhancement

Improve existing content with AI assistance.

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

# Load existing content
with open("my_lesson.md", "r") as f:
    existing_content = f.read()

# Enhance content
enhanced = assistant.enhance_content(
    content=existing_content,
    enhancements=[
        "add_visuals",
        "add_differentiation",
        "add_technology_integration",
        "improve_engagement",
        "add_formative_assessments"
    ]
)

# Save enhanced version
enhanced.save("my_lesson_enhanced.md")
```

### Content Translation

Translate educational content to different languages.

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

# Generate in English
lesson = assistant.generate_lesson_plan(
    subject="Mathematics",
    topic="Fractions",
    grade_level="Grade 4"
)

# Translate to Spanish
lesson_spanish = assistant.translate_content(
    content=lesson,
    target_language="es",
    maintain_formatting=True
)

lesson_spanish.save("fracciones_leccion.pdf")
```

## Best Practices

### 1. Be Specific in Your Requests

❌ **Not Specific:**
```python
lesson = assistant.generate_lesson_plan(
    subject="Science",
    topic="Animals"
)
```

✅ **Specific:**
```python
lesson = assistant.generate_lesson_plan(
    subject="Life Science",
    topic="Vertebrate and Invertebrate Classification",
    grade_level="Grade 5",
    duration="60 minutes",
    prior_knowledge=["basic animal characteristics"],
    objectives=[
        "Distinguish between vertebrates and invertebrates",
        "Classify animals into major groups",
        "Identify characteristics of each group"
    ]
)
```

### 2. Provide Context

```python
quiz = assistant.create_quiz(
    topic="Pythagorean Theorem",
    
    # Add context for better questions
    context="""
    Students have completed:
    - Basic right triangle properties
    - Square roots and exponents
    - Simple algebraic equations
    This is their first assessment on the Pythagorean Theorem.
    """,
    
    difficulty="intermediate",
    num_questions=12
)
```

### 3. Use Appropriate Difficulty Levels

Match difficulty to your students' capabilities:

- **Beginner**: Basic recall, simple concepts
- **Intermediate**: Application, analysis
- **Advanced**: Synthesis, evaluation, complex problems

### 4. Review and Customize

Always review generated content and customize as needed:

```python
# Generate base content
lesson = assistant.generate_lesson_plan(
    subject="History",
    topic="Civil Rights Movement"
)

# Review and modify
lesson.objectives.append("Connect past events to current issues")
lesson.materials.append("Documentary clips")
lesson.duration = "90 minutes"  # Extend for discussion

# Save customized version
lesson.save("civil_rights_lesson_final.pdf")
```

### 5. Save Your Work

```python
# Save in multiple formats
lesson.save("lesson.md")           # Markdown
lesson.export_pdf("lesson.pdf")    # PDF
lesson.export_html("lesson.html")  # HTML
lesson.to_json("lesson.json")      # JSON for later editing
```

## Tips & Tricks

### Quick Content Generation

```python
# Use defaults for speed
assistant = ContentAssistant(use_defaults=True)

# Quick lesson with minimal parameters
lesson = assistant.generate_lesson_plan(
    subject="Math",
    topic="Division",
    grade_level="Grade 3"
)
```

### Reusing Content

```python
# Save as template for reuse
lesson.save_as_template("division_template.yaml")

# Load and modify later
new_lesson = assistant.load_template("division_template.yaml")
new_lesson.topic = "Multiplication"
new_lesson.regenerate()
```

### Collaborative Content

```python
# Generate base content
lesson = assistant.generate_lesson_plan(subject="Science", topic="Photosynthesis")

# Export for team review
lesson.export("draft_lesson.docx")  # Editable Word format

# Reimport after edits
final_lesson = assistant.import_content("draft_lesson_reviewed.docx")
```

## Troubleshooting

### Common Issues

**Issue: Generated content doesn't match expectations**
- Solution: Provide more specific parameters and context
- Use the `style` parameter to adjust tone
- Add `examples` parameter with desired style samples

**Issue: Content too basic or too advanced**
- Solution: Adjust `difficulty` and `grade_level` parameters
- Provide `prior_knowledge` context
- Use `depth` parameter ("overview", "standard", "comprehensive")

**Issue: Missing components in lesson plans**
- Solution: Explicitly request components:
```python
lesson = assistant.generate_lesson_plan(
    ...,
    include_warmup=True,
    include_homework=True,
    include_assessments=True,
    include_differentiation=True
)
```

**Issue: Export format not working**
- Solution: Check file extension and installed dependencies
```bash
pip install reportlab  # For PDF
pip install python-docx  # For DOCX
```

### Getting Help

1. Check the [FAQ](../faq.md)
2. Review [Troubleshooting Guide](../troubleshooting.md)
3. Search [GitHub Issues](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues)
4. Ask in [Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)

## Next Steps

- Explore [API Documentation](../api/overview.md) for detailed technical reference
- Check out [Examples](../examples/) for more use cases
- Read [Configuration Guide](configuration.md) to customize settings
- Join the community and share your experiences!

---

[← Back to Documentation Index](../index.md)
