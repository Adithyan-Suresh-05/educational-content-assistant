# Contributing to Educational Content Assistant

Thank you for your interest in contributing to the Educational Content Assistant! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [How to Contribute](#how-to-contribute)
5. [Coding Standards](#coding-standards)
6. [Testing Guidelines](#testing-guidelines)
7. [Documentation](#documentation)
8. [Pull Request Process](#pull-request-process)
9. [Community](#community)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. We pledge to make participation in our project a harassment-free experience for everyone, regardless of:

- Age, body size, disability, ethnicity
- Gender identity and expression
- Level of experience, education
- Nationality, personal appearance, race, religion
- Sexual identity and orientation

### Our Standards

**Positive behaviors include:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behaviors include:**
- Trolling, insulting/derogatory comments, personal or political attacks
- Public or private harassment
- Publishing others' private information without permission
- Other conduct which could reasonably be considered inappropriate

## Getting Started

### Prerequisites

Before contributing, ensure you have:

- Python 3.8 or higher installed
- Git installed and configured
- A GitHub account
- Familiarity with Python programming
- Understanding of educational content principles (helpful but not required)

### First Contributions

If you're new to open source, here are some good first issues:

- Documentation improvements
- Bug fixes with clear reproduction steps
- Adding tests for existing functionality
- Improving error messages
- Adding examples

Look for issues labeled:
- `good first issue`
- `help wanted`
- `documentation`
- `bug`

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/YOUR_USERNAME/educational-content-assistant.git
cd educational-content-assistant

# Add upstream remote
git remote add upstream https://github.com/Adithyan-Suresh-05/educational-content-assistant.git
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install Development Dependencies

```bash
# Install project in editable mode with dev dependencies
pip install -e ".[dev]"

# Or if using requirements files
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 4. Install Pre-commit Hooks

```bash
# Install pre-commit hooks
pre-commit install

# Test hooks (optional)
pre-commit run --all-files
```

### 5. Set Up Configuration

```bash
# Copy example config
cp .env.example .env

# Edit .env with your settings (API keys for testing, etc.)
```

### 6. Verify Setup

```bash
# Run tests to ensure everything works
pytest

# Check code style
flake8 src/
black --check src/

# Run type checker
mypy src/
```

## How to Contribute

### Reporting Bugs

Before creating a bug report:

1. **Check existing issues** to avoid duplicates
2. **Use the latest version** to see if the bug persists
3. **Collect information** about the bug

**Good bug reports include:**

- **Clear title** describing the issue
- **Steps to reproduce** the behavior
- **Expected behavior** vs actual behavior
- **Environment details** (OS, Python version, package versions)
- **Code samples** or minimal reproducible example
- **Error messages** and stack traces

**Bug Report Template:**

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Call function '...'
2. With parameters '...'
3. See error

**Expected behavior**
What you expected to happen.

**Actual behavior**
What actually happened.

**Environment:**
- OS: [e.g., Windows 11]
- Python version: [e.g., 3.10.5]
- Package version: [e.g., 1.2.3]

**Additional context**
Add any other context about the problem.
```

### Suggesting Features

Before suggesting a feature:

1. **Check the roadmap** and existing feature requests
2. **Consider the scope** - does it fit the project goals?
3. **Think about use cases** - who will benefit?

**Feature Request Template:**

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives you've considered**
Other approaches you've thought about.

**Use cases**
Who would use this and how?

**Additional context**
Mockups, examples, or other context.
```

### Contributing Code

#### Step 1: Create a Branch

```bash
# Update your local main branch
git checkout main
git pull upstream main

# Create a feature branch
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

**Branch naming conventions:**
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `refactor/` - Code refactoring
- `test/` - Test additions or changes

#### Step 2: Make Changes

- Write clean, readable code
- Follow the coding standards (see below)
- Add/update tests
- Update documentation
- Commit logical chunks of work

#### Step 3: Test Your Changes

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_generators.py

# Run with coverage
pytest --cov=src tests/

# Check code style
flake8 src/
black src/
isort src/

# Type checking
mypy src/
```

#### Step 4: Commit Changes

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "Add feature: lesson plan customization

- Add support for custom lesson plan templates
- Include tests for template loading
- Update documentation with examples"
```

**Commit Message Guidelines:**

- Use present tense ("Add feature" not "Added feature")
- First line: brief summary (50 chars or less)
- Blank line after first line
- Detailed description if needed
- Reference issues: "Fixes #123" or "Closes #456"

**Examples:**

```
Fix quiz generation timeout issue

The quiz generator was timing out for large question sets.
Implemented batching and async processing to handle this.

Fixes #789
```

```
Add support for Spanish language content

- Add Spanish prompt templates
- Update configuration options
- Include Spanish examples
- Add tests for Spanish generation

Closes #234
```

#### Step 5: Push and Create Pull Request

```bash
# Push to your fork
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Coding Standards

### Python Style Guide

We follow **PEP 8** with some project-specific conventions.

#### Code Formatting

```python
# Use Black for formatting (line length 88)
black src/

# Use isort for import sorting
isort src/
```

#### Naming Conventions

```python
# Classes: PascalCase
class LessonPlanGenerator:
    pass

# Functions and variables: snake_case
def generate_lesson_plan():
    user_input = get_input()

# Constants: UPPER_SNAKE_CASE
MAX_RETRY_ATTEMPTS = 3
DEFAULT_TIMEOUT = 30

# Private methods: _leading_underscore
def _internal_helper():
    pass
```

#### Docstrings

Use Google-style docstrings:

```python
def generate_quiz(topic: str, num_questions: int = 10, 
                  difficulty: str = "intermediate") -> Quiz:
    """Generate a quiz on the specified topic.
    
    Creates a quiz with multiple question types based on the topic
    and difficulty level. Questions are validated and formatted
    according to educational standards.
    
    Args:
        topic: The subject matter for the quiz.
        num_questions: Number of questions to generate. Defaults to 10.
        difficulty: Difficulty level - "beginner", "intermediate", or 
                   "advanced". Defaults to "intermediate".
    
    Returns:
        A Quiz object containing the generated questions and metadata.
        
    Raises:
        ValueError: If topic is empty or num_questions is negative.
        GenerationError: If quiz generation fails.
        
    Example:
        >>> quiz = generate_quiz("Photosynthesis", num_questions=15)
        >>> print(quiz.title)
        'Photosynthesis Quiz'
    """
    # Implementation
```

#### Type Hints

Use type hints for all function signatures:

```python
from typing import List, Optional, Dict, Any

def create_lesson(
    subject: str,
    topic: str,
    objectives: List[str],
    config: Optional[Dict[str, Any]] = None
) -> LessonPlan:
    """Create a lesson plan."""
    pass
```

#### Error Handling

```python
# Use specific exceptions
class GenerationError(Exception):
    """Raised when content generation fails."""
    pass

class ValidationError(Exception):
    """Raised when validation fails."""
    pass

# Provide helpful error messages
def validate_input(data: Dict) -> None:
    if "topic" not in data:
        raise ValidationError(
            "Missing required field 'topic'. "
            "Please provide a topic for the lesson."
        )
```

#### Code Organization

```python
# Standard library imports first
import os
import sys
from typing import List, Dict

# Third-party imports second
import yaml
from pydantic import BaseModel

# Local imports last
from educational_assistant.generators import BaseGenerator
from educational_assistant.utils import validate_config
```

### Code Quality Tools

```bash
# Linting
flake8 src/ --max-line-length=88 --extend-ignore=E203

# Formatting
black src/

# Import sorting
isort src/

# Type checking
mypy src/ --strict

# Security checking
bandit -r src/
```

## Testing Guidelines

### Test Structure

```
tests/
├── unit/              # Unit tests for individual components
│   ├── test_generators.py
│   ├── test_validators.py
│   └── test_utils.py
├── integration/       # Integration tests
│   ├── test_api.py
│   └── test_workflows.py
└── fixtures/          # Test data and fixtures
    ├── sample_lessons.json
    └── mock_responses.py
```

### Writing Tests

```python
import pytest
from educational_assistant import ContentAssistant

class TestLessonGeneration:
    """Tests for lesson plan generation."""
    
    @pytest.fixture
    def assistant(self):
        """Create a test ContentAssistant instance."""
        return ContentAssistant(config={"test_mode": True})
    
    def test_basic_lesson_generation(self, assistant):
        """Test basic lesson plan generation."""
        lesson = assistant.generate_lesson_plan(
            subject="Math",
            topic="Addition",
            grade_level="Grade 1"
        )
        
        assert lesson.subject == "Math"
        assert lesson.topic == "Addition"
        assert len(lesson.objectives) > 0
    
    def test_invalid_grade_level_raises_error(self, assistant):
        """Test that invalid grade level raises ValueError."""
        with pytest.raises(ValueError, match="Invalid grade level"):
            assistant.generate_lesson_plan(
                subject="Math",
                topic="Addition",
                grade_level="Grade 999"
            )
    
    @pytest.mark.parametrize("subject,topic", [
        ("Math", "Fractions"),
        ("Science", "Photosynthesis"),
        ("History", "Civil War")
    ])
    def test_multiple_subjects(self, assistant, subject, topic):
        """Test lesson generation for multiple subjects."""
        lesson = assistant.generate_lesson_plan(
            subject=subject,
            topic=topic,
            grade_level="Grade 5"
        )
        assert lesson.subject == subject
        assert lesson.topic == topic
```

### Test Coverage

```bash
# Run with coverage
pytest --cov=src --cov-report=html --cov-report=term

# View coverage report
open htmlcov/index.html  # macOS
start htmlcov/index.html  # Windows
```

**Target:** Maintain >80% code coverage for all new code.

### Mocking

```python
from unittest.mock import Mock, patch

def test_ai_provider_call(assistant):
    """Test that AI provider is called correctly."""
    with patch('educational_assistant.providers.OpenAIProvider') as mock_provider:
        mock_instance = Mock()
        mock_instance.generate.return_value = "Sample lesson content"
        mock_provider.return_value = mock_instance
        
        lesson = assistant.generate_lesson_plan(
            subject="Math",
            topic="Algebra"
        )
        
        mock_instance.generate.assert_called_once()
```

## Documentation

### Code Documentation

- **Docstrings** for all public functions, classes, and modules
- **Type hints** for function parameters and return values
- **Comments** for complex logic (but prefer self-documenting code)

### User Documentation

When adding features, update:

- **README.md** - If it affects basic usage
- **API docs** - For new API methods
- **User Guide** - For user-facing features
- **Examples** - Add working examples

### Documentation Style

- Use clear, simple language
- Provide code examples
- Include common use cases
- Mention potential pitfalls

## Pull Request Process

### Before Submitting

- [ ] Tests pass locally
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] Branch is up to date with main

### PR Description Template

```markdown
## Description
Brief description of changes and motivation.

## Type of Change
- [ ] Bug fix (non-breaking change fixing an issue)
- [ ] New feature (non-breaking change adding functionality)
- [ ] Breaking change (fix or feature causing existing functionality to change)
- [ ] Documentation update

## How Has This Been Tested?
Describe the tests you ran and how to reproduce.

## Checklist
- [ ] My code follows the project's style guidelines
- [ ] I have performed a self-review of my code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes

## Screenshots (if applicable)

## Related Issues
Fixes #(issue number)
```

### Review Process

1. **Automated checks** must pass (tests, linting, coverage)
2. **Code review** by at least one maintainer
3. **Discussion** of any concerns or suggestions
4. **Approval** and merge by maintainer

### After Your PR is Merged

```bash
# Update your local repository
git checkout main
git pull upstream main

# Delete feature branch
git branch -d feature/your-feature-name
git push origin --delete feature/your-feature-name
```

## Community

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Questions, ideas, and general discussion
- **Pull Requests**: Code review and technical discussion

### Getting Help

- Check the [Documentation](docs/)
- Search [existing issues](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues)
- Ask in [Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)

### Recognition

Contributors are recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project README

## Questions?

If you have questions about contributing, please:

1. Check this guide thoroughly
2. Search existing issues and discussions
3. Open a new discussion if needed

Thank you for contributing to Educational Content Assistant! 🎓

---

[← Back to Documentation Index](docs/index.md)
