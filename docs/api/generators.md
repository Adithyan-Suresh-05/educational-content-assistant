# Content Generators API

Comprehensive documentation for all content generation modules.

## LessonPlanGenerator

Generate comprehensive, standards-aligned lesson plans.

### Class Definition

```python
from educational_assistant.generators import LessonPlanGenerator

generator = LessonPlanGenerator(
    style="formal",           # "formal", "casual", "conversational"
    include_objectives=True,  # Include learning objectives
    include_standards=True,   # Include educational standards
    include_assessments=True  # Include assessment methods
)
```

### Methods

#### generate()

```python
lesson = generator.generate(
    subject: str,                    # Required: Subject area
    topic: str,                      # Required: Lesson topic
    grade_level: str,                # Required: Target grade
    duration: str = "45 minutes",    # Lesson duration
    objectives: List[str] = None,    # Learning objectives
    standards: List[str] = None,     # Educational standards
    materials: List[str] = None,     # Required materials
    prior_knowledge: List[str] = None,  # Prerequisite knowledge
    differentiation: List[str] = None,  # Differentiation strategies
    technology: List[str] = None,    # Technology integration
    vocabulary: List[str] = None,    # Key vocabulary
    homework: bool = True,           # Include homework
    extensions: bool = True          # Include extensions
) -> LessonPlan
```

**Example:**

```python
from educational_assistant.generators import LessonPlanGenerator

generator = LessonPlanGenerator()

lesson = generator.generate(
    subject="Mathematics",
    topic="Introduction to Quadratic Equations",
    grade_level="Grade 9",
    duration="60 minutes",
    objectives=[
        "Understand the standard form of a quadratic equation",
        "Identify coefficients in quadratic equations",
        "Solve simple quadratic equations by factoring"
    ],
    standards=["CCSS.MATH.CONTENT.HSA.REI.B.4"],
    differentiation=["visual", "kinesthetic", "verbal"],
    technology=["graphing calculator", "interactive whiteboard"]
)

# Save the lesson
lesson.save("quadratic_equations_lesson.md")
```

## QuizGenerator

Create various types of assessments and quizzes.

### Class Definition

```python
from educational_assistant.generators import QuizGenerator

generator = QuizGenerator(
    randomize_questions=True,     # Randomize question order
    randomize_options=True,       # Randomize answer options
    include_answer_key=True,      # Generate answer key
    include_explanations=True     # Include answer explanations
)
```

### Methods

#### generate()

```python
quiz = generator.generate(
    topic: str,                      # Required: Quiz topic
    question_types: List[str],       # Types of questions
    num_questions: int = 10,         # Number of questions
    difficulty: str = "intermediate", # Difficulty level
    points_per_question: int = 1,    # Points per question
    time_limit: str = None,          # Time limit
    instructions: str = None,        # Custom instructions
    context: str = None,             # Additional context
    learning_objectives: List[str] = None
) -> Quiz
```

**Question Types:**
- `multiple_choice` - Multiple choice questions (4 options)
- `true_false` - True/False questions
- `short_answer` - Short answer questions
- `essay` - Essay questions
- `matching` - Matching questions
- `fill_in_blank` - Fill in the blank questions
- `ordering` - Sequence/ordering questions

**Difficulty Levels:**
- `beginner` - Basic recall and understanding
- `intermediate` - Application and analysis
- `advanced` - Synthesis and evaluation
- `mixed` - Mix of difficulty levels

**Example:**

```python
from educational_assistant.generators import QuizGenerator

generator = QuizGenerator(include_answer_key=True)

quiz = generator.generate(
    topic="World War II",
    question_types=["multiple_choice", "true_false", "short_answer"],
    num_questions=15,
    difficulty="intermediate",
    points_per_question=2,
    time_limit="30 minutes",
    learning_objectives=[
        "Identify major events of WWII",
        "Analyze causes and effects",
        "Evaluate historical significance"
    ]
)

# Export to PDF
quiz.export_pdf("wwii_quiz.pdf")

# Get answer key
answer_key = quiz.get_answer_key()
```

## StudyGuideGenerator

Create comprehensive study guides and review materials.

### Class Definition

```python
from educational_assistant.generators import StudyGuideGenerator

generator = StudyGuideGenerator(
    style="outline",              # "outline", "detailed", "visual"
    include_diagrams=True,        # Include visual aids
    include_examples=True,        # Include examples
    include_practice=True,        # Include practice questions
    summary_length="standard"     # "brief", "standard", "comprehensive"
)
```

### Methods

#### generate()

```python
study_guide = generator.generate(
    subject: str,                    # Required: Subject
    topic: str,                      # Required: Topic
    subtopics: List[str] = None,     # Specific subtopics
    grade_level: str = None,         # Target grade level
    depth: str = "standard",         # Content depth
    format: str = "outline",         # Format style
    include_diagrams: bool = True,   # Visual aids
    include_practice_questions: bool = True,
    include_key_terms: bool = True,  # Vocabulary section
    include_summary: bool = True,    # Summary section
    num_practice_questions: int = 5  # Number of practice questions
) -> StudyGuide
```

**Example:**

```python
from educational_assistant.generators import StudyGuideGenerator

generator = StudyGuideGenerator()

study_guide = generator.generate(
    subject="Biology",
    topic="Cellular Respiration",
    subtopics=[
        "Glycolysis",
        "Krebs Cycle",
        "Electron Transport Chain"
    ],
    grade_level="Grade 11",
    depth="comprehensive",
    include_diagrams=True,
    include_practice_questions=True,
    num_practice_questions=10
)

study_guide.save("cellular_respiration_guide.pdf")
```

## AssignmentGenerator

Generate various types of assignments and homework.

### Class Definition

```python
from educational_assistant.generators import AssignmentGenerator

generator = AssignmentGenerator(
    include_rubric=True,         # Generate grading rubric
    include_instructions=True,   # Detailed instructions
    include_examples=True        # Example responses
)
```

### Methods

#### generate()

```python
assignment = generator.generate(
    subject: str,                    # Required: Subject
    topic: str,                      # Required: Topic
    assignment_type: str,            # Type of assignment
    difficulty: str = "intermediate",
    estimated_time: str = None,      # Completion time
    total_points: int = 100,         # Total points
    requirements: List[str] = None,  # Specific requirements
    rubric_criteria: List[str] = None,  # Grading criteria
    format_requirements: str = None, # Format specifications
    resources: List[str] = None,     # Required resources
    submission_format: str = None    # How to submit
) -> Assignment
```

**Assignment Types:**
- `essay` - Written essay
- `research` - Research paper/project
- `problem_set` - Math/science problems
- `project` - Creative/practical project
- `presentation` - Oral presentation
- `lab_report` - Laboratory report
- `reflection` - Reflective writing
- `analysis` - Critical analysis

**Example:**

```python
from educational_assistant.generators import AssignmentGenerator

generator = AssignmentGenerator(include_rubric=True)

assignment = generator.generate(
    subject="English Literature",
    topic="Character Analysis in Macbeth",
    assignment_type="essay",
    difficulty="advanced",
    estimated_time="3-5 hours",
    total_points=100,
    requirements=[
        "5-7 pages, double-spaced",
        "MLA format",
        "Minimum 5 scholarly sources",
        "Focus on one main character"
    ],
    rubric_criteria=[
        "Thesis and argument",
        "Evidence and analysis",
        "Organization and structure",
        "Writing quality",
        "Citation and format"
    ]
)

# Get the rubric
rubric = assignment.get_rubric()
print(rubric)

# Export assignment
assignment.export("macbeth_assignment.pdf")
```

## Common Parameters

### Subject Areas
- `"Mathematics"` / `"Math"`
- `"Science"` (Biology, Chemistry, Physics)
- `"English"` / `"Language Arts"`
- `"Social Studies"` / `"History"`
- `"Foreign Languages"`
- `"Arts"`
- `"Physical Education"`

### Grade Levels
- `"Kindergarten"` - `"Grade 12"`
- `"College"` / `"University"`
- `"Adult Education"`

### Duration Formats
- `"45 minutes"`
- `"1 hour"`
- `"90 minutes"`
- `"2 hours"`
- `"1 week"`

## Advanced Usage

### Custom Configuration

```python
from educational_assistant.generators import LessonPlanGenerator

generator = LessonPlanGenerator(
    config={
        "model": "gpt-4",
        "temperature": 0.7,
        "max_tokens": 3000,
        "style_guide": "custom_style.yaml"
    }
)
```

### Batch Generation

```python
from educational_assistant.generators import BatchGenerator

batch = BatchGenerator()

# Generate multiple lessons
lessons = batch.generate_lessons(
    subject="Science",
    topics=["Atoms", "Molecules", "Chemical Reactions"],
    grade_level="Grade 8"
)

# Save all
for lesson in lessons:
    lesson.save(f"{lesson.topic}.md")
```

### Template Customization

```python
from educational_assistant.generators import LessonPlanGenerator

generator = LessonPlanGenerator()

# Load custom template
generator.load_template("my_template.yaml")

# Generate with template
lesson = generator.generate(
    subject="Math",
    topic="Fractions",
    template="my_template"
)
```

## Error Handling

```python
from educational_assistant.generators import (
    LessonPlanGenerator,
    GenerationError,
    ValidationError
)

try:
    generator = LessonPlanGenerator()
    lesson = generator.generate(
        subject="Math",
        topic="Algebra"
    )
except ValidationError as e:
    print(f"Invalid parameters: {e}")
except GenerationError as e:
    print(f"Generation failed: {e}")
```

---

[← Back to API Overview](overview.md) | [Next: Assessment Tools →](assessments.md)
