# Quick Start Guide

Get started with Educational Content Assistant in just a few minutes!

## 5-Minute Quick Start

### Step 1: Installation

```bash
git clone https://github.com/Adithyan-Suresh-05/educational-content-assistant.git
cd educational-content-assistant
pip install -r requirements.txt
```

### Step 2: Basic Setup

Create a `.env` file (optional for basic use):
```bash
cp .env.example .env
```

### Step 3: Your First Content Generation

**Python API:**
```python
from educational_assistant import ContentAssistant

# Initialize
assistant = ContentAssistant()

# Generate a simple lesson plan
lesson = assistant.generate_lesson_plan(
    subject="Science",
    topic="Solar System",
    grade_level="Grade 5",
    duration="45 minutes"
)

print(lesson)
```

**Command Line:**
```bash
python main.py generate --type lesson --subject "Science" --topic "Solar System"
```

## Common Use Cases

### 1. Creating a Lesson Plan

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

lesson = assistant.generate_lesson_plan(
    subject="Mathematics",
    topic="Fractions",
    grade_level="Grade 4",
    duration="60 minutes",
    objectives=[
        "Understand what fractions represent",
        "Compare and order fractions",
        "Add simple fractions"
    ]
)

# Save to file
lesson.save("fractions_lesson.md")
```

### 2. Generating Quiz Questions

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

quiz = assistant.create_quiz(
    topic="World War II",
    question_types=["multiple_choice", "true_false", "short_answer"],
    difficulty="intermediate",
    num_questions=15
)

# Export as JSON
quiz.export("wwii_quiz.json")

# Or export as PDF
quiz.export_pdf("wwii_quiz.pdf")
```

### 3. Creating Study Guides

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

study_guide = assistant.create_study_guide(
    subject="Biology",
    topic="Cellular Respiration",
    include_diagrams=True,
    include_practice_questions=True
)

study_guide.save("cellular_respiration_guide.pdf")
```

### 4. Generating Assignments

```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()

assignment = assistant.create_assignment(
    subject="English Literature",
    topic="Shakespeare's Macbeth",
    assignment_type="essay",
    difficulty="advanced",
    rubric=True
)

print(assignment.instructions)
print(assignment.rubric)
```

## Command Line Interface

### Basic Commands

**Generate Content:**
```bash
# Lesson plan
python main.py generate --type lesson --subject "History" --topic "American Revolution" --grade 8

# Quiz
python main.py generate --type quiz --topic "Photosynthesis" --questions 10 --difficulty medium

# Study guide
python main.py generate --type study-guide --subject "Chemistry" --topic "Periodic Table"
```

**List Available Templates:**
```bash
python main.py templates list
```

**Export Content:**
```bash
python main.py export --input lesson.json --format pdf --output lesson.pdf
```

### Advanced Commands

**Batch Generation:**
```bash
python main.py batch --config batch_config.yaml
```

**Interactive Mode:**
```bash
python main.py interactive
```

## Configuration Basics

### Simple Configuration

Create a `config.yaml` file:

```yaml
# Default settings
default_language: "en"
output_format: "markdown"

# Content preferences
content:
  include_objectives: true
  include_assessments: true
  adaptive_difficulty: true

# Output settings
output:
  save_history: true
  auto_backup: true
  output_directory: "./generated_content"
```

### Environment Variables

Set in your `.env` file:

```env
# Basic settings
EDUCATIONAL_ASSISTANT_LANGUAGE=en
EDUCATIONAL_ASSISTANT_OUTPUT_DIR=./output

# Optional: AI service configuration
OPENAI_API_KEY=your_key_here
MODEL_NAME=gpt-4
```

## Tips for Best Results

### 1. Be Specific
```python
# ❌ Not specific
assistant.generate_lesson_plan(subject="Math", topic="Numbers")

# ✅ Specific
assistant.generate_lesson_plan(
    subject="Mathematics",
    topic="Comparing and Ordering Decimals",
    grade_level="Grade 5",
    duration="45 minutes",
    learning_style="visual"
)
```

### 2. Use Context
```python
# Provide context for better results
assistant.create_quiz(
    topic="Pythagorean Theorem",
    context="Students have already learned about right triangles",
    prior_knowledge=["basic geometry", "square roots"],
    difficulty="intermediate"
)
```

### 3. Customize Output
```python
# Customize the generated content
lesson = assistant.generate_lesson_plan(
    subject="English",
    topic="Persuasive Writing",
    include_warmup=True,
    include_homework=True,
    differentiation=["visual", "kinesthetic"],
    technology_integration=["tablets", "interactive_board"]
)
```

## Next Steps

Now that you're familiar with the basics:

1. **Explore Advanced Features**: Read the [User Guide](user-guide.md)
2. **Learn the API**: Check the [API Documentation](../api/overview.md)
3. **See More Examples**: Browse [Examples & Tutorials](../examples/)
4. **Customize Settings**: Review [Configuration Guide](configuration.md)
5. **Join Community**: Participate in [Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)

## Common Questions

**Q: Do I need an API key to use this?**
A: Basic functionality works without API keys. Advanced AI features may require keys from OpenAI or similar services.

**Q: Can I use this offline?**
A: Yes, basic features work offline. Some AI-powered features require internet connectivity.

**Q: What formats can I export to?**
A: PDF, Markdown, HTML, JSON, DOCX, and plain text are supported.

**Q: Is this free to use?**
A: Yes, the software is open source and free. Some AI services may have costs.

## Troubleshooting Quick Tips

**Installation Issues:**
```bash
# Update pip
pip install --upgrade pip

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Import Errors:**
```python
# Ensure you're in the right directory
import sys
sys.path.append('/path/to/educational-content-assistant')
```

**For more help**, see the [Troubleshooting Guide](../troubleshooting.md).

---

[← Back to Documentation Index](../index.md) | [Next: User Guide →](user-guide.md)
