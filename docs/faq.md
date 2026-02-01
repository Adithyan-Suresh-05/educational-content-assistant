# FAQ - Frequently Asked Questions

## General Questions

### What is Educational Content Assistant?

Educational Content Assistant is an AI-powered tool designed to help educators create high-quality educational materials including lesson plans, quizzes, study guides, and assignments. It leverages artificial intelligence to streamline content creation while maintaining educational standards.

### Who can use this tool?

- **Teachers** at all grade levels
- **Curriculum developers** and instructional designers
- **Tutors** and education consultants
- **Content creators** for educational platforms
- **Students** creating study materials
- **Homeschooling parents**

### Is it free to use?

Yes, the Educational Content Assistant software is free and open source under the MIT License. However, some AI providers (like OpenAI) may have costs associated with API usage.

### What educational standards does it support?

The tool can align content with various standards including:
- Common Core State Standards (CCSS)
- Next Generation Science Standards (NGSS)
- State-specific standards
- International standards (IB, Cambridge, etc.)

## Installation & Setup

### What are the system requirements?

**Minimum:**
- Python 3.8 or higher
- 4GB RAM
- 500MB storage

**Recommended:**
- Python 3.10 or higher
- 8GB+ RAM
- 2GB storage

### Do I need an API key?

Basic functionality works without API keys. Advanced AI-powered features require:
- OpenAI API key (for GPT models)
- OR Anthropic API key (for Claude models)
- OR a local model setup

### How do I get an API key?

**OpenAI:**
1. Visit [platform.openai.com](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API keys section
4. Create a new API key

**Anthropic:**
1. Visit [console.anthropic.com](https://console.anthropic.com/)
2. Sign up for access
3. Create an API key

### Installation failed. What should I do?

**Try these solutions:**

1. **Update pip:**
```bash
pip install --upgrade pip
```

2. **Use virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

3. **Check Python version:**
```bash
python --version  # Should be 3.8+
```

4. **Install with --user flag:**
```bash
pip install --user -r requirements.txt
```

## Usage Questions

### How do I generate a basic lesson plan?

**Python:**
```python
from educational_assistant import ContentAssistant

assistant = ContentAssistant()
lesson = assistant.generate_lesson_plan(
    subject="Math",
    topic="Fractions",
    grade_level="Grade 4"
)
lesson.save("fractions_lesson.pdf")
```

**CLI:**
```bash
python main.py generate --type lesson --subject "Math" --topic "Fractions" --grade 4
```

### Can I customize the generated content?

Yes! You can:
1. Modify generated content directly
2. Use custom templates
3. Provide detailed parameters
4. Enhance existing content

```python
# Enhance existing content
enhanced = assistant.enhance_content(
    content=existing_lesson,
    enhancements=["add_visuals", "add_assessments"]
)
```

### What output formats are supported?

- PDF
- Microsoft Word (DOCX)
- HTML
- Markdown
- JSON

### Can I use this offline?

Basic features work offline. AI-powered generation requires internet connectivity unless you set up a local model.

### How do I create bilingual content?

```python
# Generate in English
lesson = assistant.generate_lesson_plan(subject="Math", topic="Algebra")

# Translate to Spanish
lesson_es = assistant.translate_content(lesson, target_language="es")

# Or generate directly in Spanish
lesson_es = assistant.generate_lesson_plan(
    subject="Matemáticas",
    topic="Álgebra",
    language="es"
)
```

## Content Quality

### How accurate is the generated content?

Generated content is based on AI models trained on vast educational resources. However:
- Always review content before use
- Verify facts and standards alignment
- Customize to your specific needs
- Use your professional judgment

### Can I trust the educational standards alignment?

The tool attempts to align with specified standards, but educators should:
- Verify alignment with local requirements
- Check against official standard documents
- Adapt as needed for your curriculum

### How do I improve content quality?

**Be specific:**
```python
# ❌ Vague
lesson = assistant.generate_lesson_plan(subject="Science", topic="Animals")

# ✅ Specific
lesson = assistant.generate_lesson_plan(
    subject="Life Science",
    topic="Vertebrate Classification Systems",
    grade_level="Grade 7",
    objectives=["Identify characteristics of vertebrates", ...],
    prior_knowledge=["basic animal taxonomy"],
    duration="60 minutes"
)
```

**Provide context:**
```python
quiz = assistant.create_quiz(
    topic="Pythagorean Theorem",
    context="Students have completed lessons on right triangles",
    difficulty="intermediate"
)
```

## Technical Questions

### What AI models does it use?

Supported AI providers:
- **OpenAI**: GPT-4, GPT-3.5-turbo
- **Anthropic**: Claude-3 (Opus, Sonnet, Haiku)
- **Local models**: Custom models via compatible interfaces

### Does it store my data?

- Generated content is cached locally (optional)
- API keys are stored in environment variables
- No data is sent to third parties except the chosen AI provider
- See each AI provider's privacy policy for their data handling

### Is my API key secure?

Best practices:
- Store in `.env` file (not in code)
- Add `.env` to `.gitignore`
- Never commit API keys to version control
- Use environment variables in production
- Rotate keys regularly

### Can I use this in a commercial setting?

Yes, the MIT License allows commercial use. However:
- Check your AI provider's terms of service
- Ensure compliance with educational regulations
- Review content before distribution

### How does caching work?

```yaml
cache:
  enabled: true
  ttl: 3600           # Cache lifetime (1 hour)
  max_size: 1000      # Maximum cached items
  backend: "file"     # file, redis, memory
```

Cached content is reused when:
- Same parameters are used
- Cache hasn't expired
- Cache is enabled

Clear cache:
```bash
python main.py cache clear
```

## Troubleshooting

### Error: "API key not found"

**Solution:**
1. Create `.env` file:
```env
OPENAI_API_KEY=your_key_here
```

2. Or set environment variable:
```bash
# Windows
set OPENAI_API_KEY=your_key_here

# macOS/Linux
export OPENAI_API_KEY=your_key_here
```

### Error: "Module not found"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Generation takes too long

**Solutions:**

1. **Use faster model:**
```python
assistant = ContentAssistant(config={"model": "gpt-3.5-turbo"})
```

2. **Reduce max_tokens:**
```python
assistant = ContentAssistant(config={"max_tokens": 1000})
```

3. **Enable caching:**
```yaml
cache:
  enabled: true
```

### Generated content is too basic/advanced

**Solution:**
```python
lesson = assistant.generate_lesson_plan(
    subject="Math",
    topic="Algebra",
    grade_level="Grade 8",  # Specify grade
    difficulty="intermediate",  # Adjust difficulty
    prior_knowledge=["equations", "variables"]  # Provide context
)
```

### Export to PDF fails

**Solution:**
```bash
# Install PDF dependencies
pip install reportlab

# Or reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

## Best Practices

### What's the best workflow?

1. **Start broad, then refine:**
```python
# Generate base content
lesson = assistant.generate_lesson_plan(subject="Science", topic="Photosynthesis")

# Review and customize
lesson.objectives.append("Connect to climate change")
lesson.duration = "90 minutes"

# Save final version
lesson.save("photosynthesis_final.pdf")
```

2. **Use templates for consistency:**
```python
# Save successful lesson as template
lesson.save_as_template("my_science_template")

# Reuse template
new_lesson = assistant.load_template("my_science_template")
```

3. **Batch similar content:**
```python
topics = ["Addition", "Subtraction", "Multiplication"]
lessons = [assistant.generate_lesson_plan(
    subject="Math", 
    topic=topic, 
    grade_level="Grade 3"
) for topic in topics]
```

### How often should I update?

```bash
# Check for updates
git fetch origin
git status

# Update to latest version
git pull origin main
pip install -r requirements.txt --upgrade
```

## Contributing & Community

### How can I contribute?

See [CONTRIBUTING.md](../CONTRIBUTING.md) for detailed guidelines. You can:
- Report bugs
- Suggest features
- Improve documentation
- Submit code changes
- Share templates

### Where can I get help?

1. Check this FAQ
2. Read the [User Guide](guides/user-guide.md)
3. Search [GitHub Issues](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues)
4. Ask in [Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)

### How do I report a bug?

[Open an issue](https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues/new) with:
- Clear description
- Steps to reproduce
- Expected vs actual behavior
- Environment details
- Error messages

## Licensing

### What license does this use?

MIT License - Free for personal and commercial use.

### Can I modify the code?

Yes! The MIT License allows:
- Use for any purpose
- Modification
- Distribution
- Private use

### Do I need to credit the project?

Not required by the license, but appreciated! You can:
- Link to the GitHub repository
- Mention in documentation
- Cite in academic work

---

**Still have questions?** Ask in [GitHub Discussions](https://github.com/Adithyan-Suresh-05/educational-content-assistant/discussions)!

[← Back to Documentation Index](index.md)
