# Configuration Guide

Complete guide to configuring the Educational Content Assistant for your needs.

## Table of Contents

1. [Configuration Overview](#configuration-overview)
2. [Environment Variables](#environment-variables)
3. [Configuration Files](#configuration-files)
4. [Application Settings](#application-settings)
5. [AI Provider Configuration](#ai-provider-configuration)
6. [Output Settings](#output-settings)
7. [Advanced Configuration](#advanced-configuration)
8. [Examples](#examples)

## Configuration Overview

The Educational Content Assistant can be configured through:

1. **Environment Variables** (`.env` file)
2. **Configuration Files** (YAML/JSON)
3. **Runtime Parameters** (Python API)
4. **Command Line Arguments** (CLI)

**Priority (highest to lowest):**
1. Runtime parameters
2. Command line arguments
3. Environment variables
4. Configuration files
5. Default values

## Environment Variables

### Basic Configuration

Create a `.env` file in the project root:

```env
# Application Settings
APP_ENV=development              # development, production, test
APP_DEBUG=true                   # Enable debug mode
LOG_LEVEL=INFO                   # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Language and Locale
DEFAULT_LANGUAGE=en              # en, es, fr, de, etc.
DEFAULT_TIMEZONE=UTC

# Output Settings
OUTPUT_DIR=./output              # Directory for generated content
CACHE_DIR=./cache                # Cache directory
TEMP_DIR=./temp                  # Temporary files directory

# AI Provider Settings
AI_PROVIDER=openai               # openai, anthropic, local
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=2000

# Alternative: Anthropic
ANTHROPIC_API_KEY=your_key_here
ANTHROPIC_MODEL=claude-3-opus-20240229

# Cache Settings
CACHE_ENABLED=true
CACHE_TTL=3600                   # Time to live in seconds
CACHE_MAX_SIZE=1000              # Maximum cache entries

# Database (if applicable)
DATABASE_URL=sqlite:///./assistant.db

# Rate Limiting
RATE_LIMIT_ENABLED=true
RATE_LIMIT_PER_MINUTE=60
```

### Security Settings

```env
# API Keys (keep these secure!)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Security Options
ENABLE_CONTENT_FILTER=true       # Filter inappropriate content
ENABLE_INPUT_VALIDATION=true     # Strict input validation
MAX_INPUT_LENGTH=10000           # Maximum input length

# SSL/TLS
VERIFY_SSL=true
SSL_CERT_PATH=/path/to/cert.pem
```

### Feature Flags

```env
# Enable/Disable Features
ENABLE_CACHING=true
ENABLE_TELEMETRY=false
ENABLE_ANALYTICS=false
ENABLE_BATCH_PROCESSING=true
ENABLE_EXPORT_PDF=true
ENABLE_EXPORT_DOCX=true
ENABLE_TEMPLATES=true
```

## Configuration Files

### Main Configuration File

Create `config.yaml` in the project root:

```yaml
# Application Configuration
app:
  name: "Educational Content Assistant"
  version: "1.0.0"
  environment: "development"
  debug: true
  
# Language and Localization
localization:
  default_language: "en"
  supported_languages: ["en", "es", "fr", "de"]
  timezone: "UTC"
  
# AI Provider Configuration
ai_provider:
  provider: "openai"  # openai, anthropic, local
  
  openai:
    model: "gpt-4"
    temperature: 0.7
    max_tokens: 2000
    top_p: 1.0
    frequency_penalty: 0.0
    presence_penalty: 0.0
    
  anthropic:
    model: "claude-3-opus-20240229"
    temperature: 0.7
    max_tokens: 2000
    
  local:
    model_path: "./models/local-model"
    device: "cpu"  # cpu, cuda, mps
    
# Content Generation Settings
generation:
  # Default parameters
  defaults:
    grade_level: "Grade 5"
    duration: "45 minutes"
    difficulty: "intermediate"
    
  # Lesson plans
  lesson_plans:
    include_objectives: true
    include_standards: true
    include_assessments: true
    include_differentiation: true
    include_homework: true
    style: "formal"  # formal, casual, conversational
    
  # Quizzes
  quizzes:
    include_answer_key: true
    include_explanations: true
    randomize_questions: true
    randomize_options: true
    default_questions: 10
    
  # Study guides
  study_guides:
    include_diagrams: true
    include_practice: true
    include_key_terms: true
    format: "outline"  # outline, detailed, visual
    
  # Assignments
  assignments:
    include_rubric: true
    include_examples: false
    detail_level: "standard"  # brief, standard, detailed
    
# Cache Configuration
cache:
  enabled: true
  backend: "file"  # file, redis, memory
  ttl: 3600
  max_size: 1000
  directory: "./cache"
  
  redis:
    host: "localhost"
    port: 6379
    db: 0
    password: null
    
# Output Configuration
output:
  directory: "./output"
  formats: ["pdf", "docx", "html", "markdown"]
  naming_convention: "{subject}_{topic}_{timestamp}"
  save_history: true
  auto_backup: true
  
# Export Settings
export:
  pdf:
    page_size: "letter"  # letter, a4, legal
    orientation: "portrait"  # portrait, landscape
    margins: [1.0, 1.0, 1.0, 1.0]  # top, right, bottom, left (inches)
    font_family: "Helvetica"
    font_size: 12
    
  docx:
    template: null  # Path to Word template
    style: "default"
    
  html:
    template: null  # Path to HTML template
    include_css: true
    
# Logging Configuration
logging:
  level: "INFO"
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  file: "logs/assistant.log"
  max_bytes: 10485760  # 10MB
  backup_count: 5
  console: true
  
# Performance Settings
performance:
  max_workers: 4
  timeout: 30
  retry_attempts: 3
  retry_delay: 1
  
# Rate Limiting
rate_limiting:
  enabled: true
  requests_per_minute: 60
  requests_per_hour: 1000
  
# Security
security:
  content_filter: true
  input_validation: true
  max_input_length: 10000
  sanitize_output: true
```

### User-Specific Configuration

Create `config.user.yaml` for personal settings (add to `.gitignore`):

```yaml
# Personal preferences
preferences:
  favorite_templates: ["stem_lesson", "essay_assignment"]
  default_subject: "Mathematics"
  default_grade: "Grade 8"
  
# Custom templates location
templates:
  directory: "./my_templates"
  
# Custom output settings
output:
  directory: "C:/Users/YourName/Documents/Lessons"
```

### Template Configuration

Create template configuration files:

```yaml
# templates/stem_lesson_template.yaml
name: "STEM Lesson Template"
type: "lesson_plan"
description: "Template for hands-on STEM lessons"

structure:
  sections:
    - safety_procedures
    - materials_list
    - hypothesis_section
    - procedure_steps
    - data_collection
    - analysis_questions
    - conclusion
    
  include:
    - objectives
    - standards
    - differentiation
    
style:
  tone: "engaging"
  format: "structured"
  
parameters:
  duration: "90 minutes"
  assessment_type: "lab_report"
```

## Application Settings

### Python API Configuration

```python
from educational_assistant import ContentAssistant

# Basic configuration
assistant = ContentAssistant(
    config_path="config.yaml",
    language="en",
    cache_enabled=True
)

# Detailed configuration
assistant = ContentAssistant(
    config={
        "ai_provider": {
            "provider": "openai",
            "model": "gpt-4",
            "temperature": 0.7
        },
        "generation": {
            "defaults": {
                "grade_level": "Grade 5",
                "difficulty": "intermediate"
            }
        },
        "cache": {
            "enabled": True,
            "ttl": 3600
        }
    }
)

# Override settings at runtime
lesson = assistant.generate_lesson_plan(
    subject="Math",
    topic="Fractions",
    config_override={
        "temperature": 0.5,
        "style": "casual"
    }
)
```

### CLI Configuration

```bash
# Use specific config file
python main.py --config custom_config.yaml generate --type lesson

# Override settings
python main.py --ai-provider anthropic --model claude-3 generate --type quiz

# Set output directory
python main.py --output-dir ./my_lessons generate --type lesson
```

## AI Provider Configuration

### OpenAI Configuration

```yaml
ai_provider:
  provider: "openai"
  
  openai:
    api_key: ${OPENAI_API_KEY}  # Reference env variable
    model: "gpt-4"
    temperature: 0.7
    max_tokens: 2000
    top_p: 1.0
    frequency_penalty: 0.0
    presence_penalty: 0.0
    timeout: 30
    max_retries: 3
    
    # Advanced options
    organization: null
    request_timeout: 60
    streaming: false
```

**Model Options:**
- `gpt-4` - Most capable, slower, more expensive
- `gpt-4-turbo` - Faster, more cost-effective
- `gpt-3.5-turbo` - Fastest, least expensive

### Anthropic Configuration

```yaml
ai_provider:
  provider: "anthropic"
  
  anthropic:
    api_key: ${ANTHROPIC_API_KEY}
    model: "claude-3-opus-20240229"
    temperature: 0.7
    max_tokens: 2000
    timeout: 30
    max_retries: 3
```

**Model Options:**
- `claude-3-opus-20240229` - Most capable
- `claude-3-sonnet-20240229` - Balanced
- `claude-3-haiku-20240307` - Fastest

### Local Model Configuration

```yaml
ai_provider:
  provider: "local"
  
  local:
    model_path: "./models/llama-2-7b"
    device: "cuda"  # cpu, cuda, mps
    batch_size: 1
    max_length: 2000
    temperature: 0.7
    top_p: 0.9
    top_k: 50
```

## Output Settings

### File Naming

```yaml
output:
  # Naming convention with placeholders
  naming_convention: "{subject}_{topic}_{grade}_{date}"
  
  # Available placeholders:
  # {subject} - Subject area
  # {topic} - Topic name
  # {grade} - Grade level
  # {type} - Content type (lesson, quiz, etc.)
  # {date} - Current date (YYYY-MM-DD)
  # {time} - Current time (HH-MM-SS)
  # {timestamp} - Unix timestamp
  # {uuid} - Unique identifier
  
  # Examples:
  # "math_fractions_grade5_2024-02-01"
  # "science_photosynthesis_lesson_20240201"
```

### Export Formats

```yaml
export:
  # PDF Settings
  pdf:
    enabled: true
    page_size: "letter"
    orientation: "portrait"
    margins: [1.0, 1.0, 1.0, 1.0]
    font_family: "Helvetica"
    font_size: 12
    header: true
    footer: true
    include_toc: false
    
  # Word Document Settings
  docx:
    enabled: true
    template: "./templates/document_template.docx"
    style_set: "default"
    include_images: true
    
  # HTML Settings
  html:
    enabled: true
    template: "./templates/html_template.html"
    include_css: true
    standalone: true
    
  # Markdown Settings
  markdown:
    enabled: true
    flavor: "github"  # github, commonmark, markdown
    include_frontmatter: true
```

## Advanced Configuration

### Performance Tuning

```yaml
performance:
  # Threading and concurrency
  max_workers: 4
  use_threading: true
  
  # Timeouts
  generation_timeout: 30
  export_timeout: 10
  
  # Retry logic
  max_retries: 3
  retry_delay: 1
  exponential_backoff: true
  
  # Memory management
  max_memory_mb: 2048
  cleanup_interval: 300
  
  # Batch processing
  batch_size: 10
  batch_timeout: 300
```

### Caching Strategy

```yaml
cache:
  # Cache backend
  backend: "redis"  # file, redis, memory
  
  # File-based cache
  file:
    directory: "./cache"
    compression: true
    
  # Redis cache
  redis:
    host: "localhost"
    port: 6379
    db: 0
    password: null
    ssl: false
    
  # Memory cache
  memory:
    max_size: 1000
    
  # Cache policies
  ttl: 3600
  max_size: 1000
  eviction_policy: "lru"  # lru, lfu, fifo
  
  # Cache keys
  include_in_key: ["subject", "topic", "grade_level", "difficulty"]
```

### Content Filtering

```yaml
security:
  content_filter:
    enabled: true
    
    # Filter settings
    block_inappropriate: true
    block_violence: true
    block_profanity: true
    
    # Educational filters
    require_age_appropriate: true
    require_curriculum_aligned: true
    
    # Custom filters
    custom_filters:
      - pattern: "forbidden_word"
        action: "block"  # block, warn, replace
      - pattern: "sensitive_topic"
        action: "warn"
```

## Examples

### Development Configuration

```yaml
# config.development.yaml
app:
  environment: "development"
  debug: true
  
ai_provider:
  provider: "openai"
  openai:
    model: "gpt-3.5-turbo"  # Cheaper for dev
    
cache:
  enabled: true
  backend: "file"
  
logging:
  level: "DEBUG"
  console: true
```

### Production Configuration

```yaml
# config.production.yaml
app:
  environment: "production"
  debug: false
  
ai_provider:
  provider: "openai"
  openai:
    model: "gpt-4"
    
cache:
  enabled: true
  backend: "redis"
  redis:
    host: "cache-server.example.com"
    
logging:
  level: "INFO"
  console: false
  file: "/var/log/assistant/app.log"
  
security:
  content_filter: true
  input_validation: true
```

### Testing Configuration

```yaml
# config.test.yaml
app:
  environment: "test"
  debug: true
  
ai_provider:
  provider: "mock"  # Use mock provider for tests
  
cache:
  enabled: false
  
logging:
  level: "WARNING"
  console: true
```

## Configuration Validation

Validate your configuration:

```bash
# Validate config file
python main.py config validate

# Show current configuration
python main.py config show

# Test AI provider connection
python main.py config test-provider
```

Or in Python:

```python
from educational_assistant import ContentAssistant
from educational_assistant.config import validate_config

# Validate configuration
config = validate_config("config.yaml")

# Test configuration
assistant = ContentAssistant(config=config)
result = assistant.test_connection()
print(f"Configuration valid: {result}")
```

## Troubleshooting

### Common Configuration Issues

**Issue: API key not found**
```bash
# Check environment variable
echo $OPENAI_API_KEY

# Set in .env file
OPENAI_API_KEY=your_key_here
```

**Issue: Config file not loaded**
```python
# Specify config path explicitly
assistant = ContentAssistant(config_path="/full/path/to/config.yaml")
```

**Issue: Cache not working**
```yaml
# Enable debug logging
logging:
  level: "DEBUG"
  
# Check cache configuration
cache:
  enabled: true
  backend: "file"
  directory: "./cache"  # Ensure directory exists and is writable
```

---

[← Back to Documentation Index](../index.md) | [Next: User Guide →](user-guide.md)
