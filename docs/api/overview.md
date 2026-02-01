# API Overview

The Educational Content Assistant provides a comprehensive Python API for programmatic content generation and management.

## Core Components

### ContentAssistant

The main entry point for the API.

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant(
    config_path="config.yaml",  # Optional
    language="en",               # Default language
    cache_enabled=True           # Enable caching
)
```

## Main Modules

### 1. Content Generators
- **LessonPlanGenerator**: Create comprehensive lesson plans
- **QuizGenerator**: Generate quizzes and assessments
- **StudyGuideGenerator**: Create study materials
- **AssignmentGenerator**: Generate homework and assignments

### 2. Assessment Tools
- **QuestionGenerator**: Create various question types
- **RubricGenerator**: Generate grading rubrics
- **FeedbackGenerator**: Provide assessment feedback

### 3. Utilities
- **ContentFormatter**: Format and style content
- **ExportManager**: Export to various formats
- **TemplateManager**: Manage content templates

## Quick Reference

### Lesson Plan Generation

```python
lesson = assistant.generate_lesson_plan(
    subject: str,              # Subject area
    topic: str,                # Specific topic
    grade_level: str,          # Target grade
    duration: str,             # Lesson duration
    objectives: List[str],     # Learning objectives
    standards: List[str],      # Educational standards
    differentiation: List[str] # Differentiation strategies
)
```

**Returns:** `LessonPlan` object

**Methods:**
- `lesson.save(filepath)` - Save to file
- `lesson.export(format)` - Export to different format
- `lesson.to_dict()` - Convert to dictionary
- `lesson.to_json()` - Convert to JSON

### Quiz Generation

```python
quiz = assistant.create_quiz(
    topic: str,                    # Quiz topic
    question_types: List[str],     # Question types
    difficulty: str,               # Difficulty level
    num_questions: int,            # Number of questions
    include_answers: bool,         # Include answer key
    context: str                   # Additional context
)
```

**Question Types:**
- `"multiple_choice"`
- `"true_false"`
- `"short_answer"`
- `"essay"`
- `"matching"`
- `"fill_in_blank"`

**Difficulty Levels:**
- `"beginner"`
- `"intermediate"`
- `"advanced"`
- `"mixed"`

### Study Guide Generation

```python
study_guide = assistant.create_study_guide(
    subject: str,                  # Subject
    topic: str,                    # Topic
    include_diagrams: bool,        # Include visuals
    include_practice_questions: bool,
    summary_style: str,            # "outline", "detailed", "visual"
    depth: str                     # "overview", "standard", "comprehensive"
)
```

### Assignment Generation

```python
assignment = assistant.create_assignment(
    subject: str,                  # Subject area
    topic: str,                    # Assignment topic
    assignment_type: str,          # Type of assignment
    difficulty: str,               # Difficulty level
    estimated_time: str,           # Completion time
    rubric: bool,                  # Include rubric
    instructions_detail: str       # "brief", "standard", "detailed"
)
```

**Assignment Types:**
- `"essay"`
- `"research"`
- `"problem_set"`
- `"project"`
- `"presentation"`
- `"lab_report"`

## Response Objects

### LessonPlan

```python
class LessonPlan:
    title: str
    subject: str
    topic: str
    grade_level: str
    duration: str
    objectives: List[str]
    materials: List[str]
    procedures: List[dict]
    assessment: dict
    differentiation: List[str]
    standards: List[str]
    
    def save(self, filepath: str) -> None
    def export(self, format: str) -> str
    def to_dict(self) -> dict
    def to_json(self) -> str
```

### Quiz

```python
class Quiz:
    title: str
    topic: str
    questions: List[Question]
    total_points: int
    estimated_time: str
    answer_key: Optional[dict]
    
    def add_question(self, question: Question) -> None
    def remove_question(self, index: int) -> None
    def shuffle_questions(self) -> None
    def export(self, format: str) -> str
    def export_pdf(self, filepath: str) -> None
```

### Question

```python
class Question:
    type: str
    text: str
    options: Optional[List[str]]
    correct_answer: Any
    points: int
    explanation: Optional[str]
    difficulty: str
    
    def to_dict(self) -> dict
    def validate(self) -> bool
```

## Configuration

### Global Configuration

```python
from educational_assistant import configure

configure(
    language="en",
    output_format="markdown",
    cache_dir="./cache",
    log_level="INFO",
    max_retries=3,
    timeout=30
)
```

### Per-Instance Configuration

```python
assistant = ContentAssistant(
    config={
        "model": "gpt-4",
        "temperature": 0.7,
        "max_tokens": 2000,
        "style": "formal"
    }
)
```

## Error Handling

```python
from educational_assistant import (
    ContentAssistant,
    GenerationError,
    ValidationError,
    ExportError
)

try:
    lesson = assistant.generate_lesson_plan(
        subject="Math",
        topic="Algebra",
        grade_level="Grade 8"
    )
except GenerationError as e:
    print(f"Generation failed: {e}")
except ValidationError as e:
    print(f"Validation failed: {e}")
except ExportError as e:
    print(f"Export failed: {e}")
```

## Advanced Features

### Custom Templates

```python
from educational_assistant import TemplateManager

# Load custom template
template_manager = TemplateManager()
template_manager.load_template("my_template.yaml")

# Use custom template
lesson = assistant.generate_lesson_plan(
    subject="Science",
    topic="Photosynthesis",
    template="my_template"
)
```

### Batch Operations

```python
from educational_assistant import BatchProcessor

processor = BatchProcessor(assistant)

# Generate multiple lessons
topics = ["Addition", "Subtraction", "Multiplication"]
lessons = processor.generate_lessons(
    subject="Math",
    topics=topics,
    grade_level="Grade 3"
)
```

### Content Enhancement

```python
# Enhance existing content
enhanced_lesson = assistant.enhance_content(
    content=existing_lesson,
    enhancements=[
        "add_visuals",
        "add_assessments",
        "increase_engagement"
    ]
)
```

## API Reference Links

- [Content Generators](generators.md) - Detailed generator documentation
- [Assessment Tools](assessments.md) - Assessment and quiz tools
- [Utilities](utils.md) - Helper functions and utilities
- [Custom Templates](templates.md) - Creating custom templates
- [Export Options](export.md) - Export formats and options

## Examples

See the [Examples Directory](../examples/) for complete working examples:

- [Basic Usage](../examples/basic_usage.py)
- [Custom Templates](../examples/custom_templates.py)
- [Batch Processing](../examples/batch_processing.py)
- [Advanced Features](../examples/advanced_features.py)

## Support

For API support:
- [GitHub Issues](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues)
- [API Discussion Forum](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)
- [Stack Overflow Tag](https://stackoverflow.com/questions/tagged/educational-content-assistant)

---

[← Back to Documentation Index](../index.md)
