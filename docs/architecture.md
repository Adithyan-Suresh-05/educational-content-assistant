# Architecture Documentation

## System Overview

The Educational Content Assistant is built with a modular, extensible architecture designed to support multiple content generation types, AI providers, and output formats.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface Layer                  │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │ Python API │  │  CLI Tool  │  │ Interactive Mode │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────┐
│                  Application Core Layer                  │
│  ┌─────────────────────────────────────────────────┐   │
│  │        ContentAssistant (Main Orchestrator)     │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────┐
│                    Service Layer                         │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
│  │  Generators  │  │ Assessments  │  │  Templates  │  │
│  │   Service    │  │   Service    │  │   Service   │  │
│  └──────────────┘  └──────────────┘  └─────────────┘  │
└─────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────┐
│                   Domain Layer                           │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
│  │ LessonPlan   │  │     Quiz     │  │ StudyGuide  │  │
│  │ Generator    │  │  Generator   │  │  Generator  │  │
│  └──────────────┘  └──────────────┘  └─────────────┘  │
│  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐  │
│  │ Assignment   │  │   Rubric     │  │  Question   │  │
│  │ Generator    │  │  Generator   │  │  Generator  │  │
│  └──────────────┘  └──────────────┘  └─────────────┘  │
└─────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────┐
│                Infrastructure Layer                      │
│  ┌──────────┐  ┌──────────┐  ┌────────┐  ┌──────────┐ │
│  │ AI/LLM   │  │  Cache   │  │Storage │  │  Export  │ │
│  │ Provider │  │  System  │  │ Layer  │  │  System  │ │
│  └──────────┘  └──────────┘  └────────┘  └──────────┘ │
└─────────────────────────────────────────────────────────┘
```

## Core Components

### 1. User Interface Layer

#### Python API
- **Purpose**: Programmatic access to all features
- **Entry Point**: `ContentAssistant` class
- **Usage**: Python scripts and applications

#### Command Line Interface (CLI)
- **Purpose**: Terminal-based operations
- **Entry Point**: `main.py`
- **Features**: Quick commands, batch operations, scripting

#### Interactive Mode
- **Purpose**: Guided, step-by-step content creation
- **Entry Point**: `python main.py interactive`
- **Features**: User-friendly prompts, validation, help text

### 2. Application Core

#### ContentAssistant (Main Orchestrator)

```python
class ContentAssistant:
    """
    Central coordinator for all content generation operations.
    Manages configuration, service initialization, and request routing.
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = self._load_config(config)
        self.generator_service = GeneratorService(self.config)
        self.assessment_service = AssessmentService(self.config)
        self.template_service = TemplateService(self.config)
        self.export_manager = ExportManager(self.config)
        
    def generate_lesson_plan(self, **kwargs) -> LessonPlan:
        """Generate a lesson plan"""
        return self.generator_service.generate_lesson_plan(**kwargs)
        
    def create_quiz(self, **kwargs) -> Quiz:
        """Create a quiz/assessment"""
        return self.assessment_service.create_quiz(**kwargs)
```

**Responsibilities:**
- Configuration management
- Service initialization and coordination
- Request validation and routing
- Error handling and logging
- Response formatting

### 3. Service Layer

#### GeneratorService

```python
class GeneratorService:
    """
    Manages content generation operations.
    Coordinates between generators and AI providers.
    """
    
    def __init__(self, config: Dict):
        self.lesson_generator = LessonPlanGenerator(config)
        self.study_guide_generator = StudyGuideGenerator(config)
        self.assignment_generator = AssignmentGenerator(config)
        self.ai_provider = AIProviderFactory.create(config)
        self.cache = CacheManager(config)
        
    def generate_lesson_plan(self, **params) -> LessonPlan:
        # Check cache
        cache_key = self._generate_cache_key(params)
        cached = self.cache.get(cache_key)
        if cached:
            return cached
            
        # Generate new content
        result = self.lesson_generator.generate(params)
        
        # Cache result
        self.cache.set(cache_key, result)
        
        return result
```

#### AssessmentService

```python
class AssessmentService:
    """
    Handles assessment and quiz generation.
    Manages question types, scoring, and answer keys.
    """
    
    def __init__(self, config: Dict):
        self.quiz_generator = QuizGenerator(config)
        self.question_generator = QuestionGenerator(config)
        self.rubric_generator = RubricGenerator(config)
        
    def create_quiz(self, **params) -> Quiz:
        questions = self.question_generator.generate_questions(params)
        quiz = self.quiz_generator.assemble_quiz(questions, params)
        return quiz
```

#### TemplateService

```python
class TemplateService:
    """
    Manages content templates.
    Loads, saves, and applies templates.
    """
    
    def load_template(self, template_name: str) -> Template:
        """Load template from storage"""
        
    def save_template(self, template: Template, name: str):
        """Save template for reuse"""
        
    def apply_template(self, template: Template, data: Dict) -> Content:
        """Apply template to generate content"""
```

### 4. Domain Layer (Generators)

#### LessonPlanGenerator

```python
class LessonPlanGenerator:
    """
    Generates comprehensive lesson plans.
    """
    
    def __init__(self, config: Dict):
        self.config = config
        self.prompt_builder = PromptBuilder("lesson_plan")
        self.validator = LessonPlanValidator()
        
    def generate(self, params: Dict) -> LessonPlan:
        # Validate input
        self.validator.validate_input(params)
        
        # Build prompt
        prompt = self.prompt_builder.build(params)
        
        # Generate content via AI
        raw_content = self._call_ai_provider(prompt)
        
        # Parse and structure
        lesson = self._parse_response(raw_content)
        
        # Validate output
        self.validator.validate_output(lesson)
        
        return lesson
```

**Key Generators:**
- `LessonPlanGenerator`
- `QuizGenerator`
- `StudyGuideGenerator`
- `AssignmentGenerator`
- `QuestionGenerator`
- `RubricGenerator`

### 5. Infrastructure Layer

#### AI Provider Interface

```python
class AIProvider(ABC):
    """Abstract interface for AI providers"""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """Generate content from prompt"""
        
    @abstractmethod
    def validate_config(self) -> bool:
        """Validate provider configuration"""

class OpenAIProvider(AIProvider):
    """OpenAI GPT implementation"""
    
class AnthropicProvider(AIProvider):
    """Anthropic Claude implementation"""
    
class LocalModelProvider(AIProvider):
    """Local model implementation"""
```

#### Cache System

```python
class CacheManager:
    """
    Manages caching of generated content.
    Supports TTL, size limits, and cache invalidation.
    """
    
    def __init__(self, config: Dict):
        self.cache_dir = config.get("cache_dir", "./cache")
        self.ttl = config.get("cache_ttl", 3600)
        self.max_size = config.get("cache_max_size", 1000)
        
    def get(self, key: str) -> Optional[Any]:
        """Retrieve from cache"""
        
    def set(self, key: str, value: Any, ttl: Optional[int] = None):
        """Store in cache"""
        
    def invalidate(self, pattern: str):
        """Invalidate cache entries"""
```

#### Export System

```python
class ExportManager:
    """
    Handles exporting content to various formats.
    """
    
    def __init__(self, config: Dict):
        self.exporters = {
            "pdf": PDFExporter(),
            "docx": DOCXExporter(),
            "html": HTMLExporter(),
            "markdown": MarkdownExporter(),
            "json": JSONExporter()
        }
        
    def export(self, content: Content, format: str, filepath: str):
        exporter = self.exporters.get(format)
        if not exporter:
            raise ValueError(f"Unsupported format: {format}")
        return exporter.export(content, filepath)
```

## Data Flow

### Content Generation Flow

```
1. User Request
   ↓
2. ContentAssistant (validation & routing)
   ↓
3. Service Layer (business logic)
   ↓
4. Generator (prompt building)
   ↓
5. AI Provider (content generation)
   ↓
6. Generator (parsing & structuring)
   ↓
7. Validator (quality checks)
   ↓
8. Cache (storage)
   ↓
9. Export (format conversion)
   ↓
10. Response to User
```

### Example: Lesson Plan Generation

```
User: assistant.generate_lesson_plan(subject="Math", topic="Fractions")
  │
  ├─> ContentAssistant.generate_lesson_plan()
  │     │
  │     ├─> Validate parameters
  │     └─> Route to GeneratorService
  │
  ├─> GeneratorService.generate_lesson_plan()
  │     │
  │     ├─> Check cache (miss)
  │     └─> Call LessonPlanGenerator
  │
  ├─> LessonPlanGenerator.generate()
  │     │
  │     ├─> Build prompt with parameters
  │     ├─> Call AI Provider (OpenAI/Claude)
  │     ├─> Parse AI response
  │     ├─> Structure as LessonPlan object
  │     └─> Validate output
  │
  ├─> Cache result
  │
  └─> Return LessonPlan to user
```

## Design Patterns

### 1. Factory Pattern
Used for creating AI providers and exporters:
```python
class AIProviderFactory:
    @staticmethod
    def create(config: Dict) -> AIProvider:
        provider_type = config.get("ai_provider", "openai")
        if provider_type == "openai":
            return OpenAIProvider(config)
        elif provider_type == "anthropic":
            return AnthropicProvider(config)
        else:
            raise ValueError(f"Unknown provider: {provider_type}")
```

### 2. Strategy Pattern
Used for different generation strategies:
```python
class GenerationStrategy(ABC):
    @abstractmethod
    def generate(self, params: Dict) -> Content:
        pass

class TemplateBasedStrategy(GenerationStrategy):
    def generate(self, params: Dict) -> Content:
        # Use templates
        
class AIBasedStrategy(GenerationStrategy):
    def generate(self, params: Dict) -> Content:
        # Use AI generation
```

### 3. Builder Pattern
Used for constructing complex prompts:
```python
class PromptBuilder:
    def __init__(self, content_type: str):
        self.content_type = content_type
        self.prompt_parts = []
        
    def add_context(self, context: str) -> 'PromptBuilder':
        self.prompt_parts.append(f"Context: {context}")
        return self
        
    def add_requirements(self, requirements: List[str]) -> 'PromptBuilder':
        self.prompt_parts.append(f"Requirements: {requirements}")
        return self
        
    def build(self) -> str:
        return "\n\n".join(self.prompt_parts)
```

### 4. Observer Pattern
Used for progress tracking and logging:
```python
class GenerationObserver(ABC):
    @abstractmethod
    def on_generation_start(self, params: Dict):
        pass
        
    @abstractmethod
    def on_generation_complete(self, result: Content):
        pass

class ProgressTracker(GenerationObserver):
    def on_generation_start(self, params: Dict):
        print(f"Starting generation: {params['topic']}")
        
    def on_generation_complete(self, result: Content):
        print(f"Completed: {result.title}")
```

## Extension Points

### Adding New Content Types

1. **Create Generator Class**
```python
class WorksheetGenerator(BaseGenerator):
    def generate(self, params: Dict) -> Worksheet:
        # Implementation
```

2. **Register in Service**
```python
class GeneratorService:
    def __init__(self, config: Dict):
        # ... existing generators
        self.worksheet_generator = WorksheetGenerator(config)
```

3. **Add API Method**
```python
class ContentAssistant:
    def create_worksheet(self, **kwargs) -> Worksheet:
        return self.generator_service.generate_worksheet(**kwargs)
```

### Adding New AI Providers

1. **Implement Provider Interface**
```python
class CustomAIProvider(AIProvider):
    def generate(self, prompt: str, **kwargs) -> str:
        # Custom implementation
        
    def validate_config(self) -> bool:
        # Validation logic
```

2. **Register in Factory**
```python
class AIProviderFactory:
    @staticmethod
    def create(config: Dict) -> AIProvider:
        # ... existing providers
        if provider_type == "custom":
            return CustomAIProvider(config)
```

### Adding Export Formats

1. **Create Exporter**
```python
class CustomExporter(BaseExporter):
    def export(self, content: Content, filepath: str) -> str:
        # Export logic
```

2. **Register in ExportManager**
```python
class ExportManager:
    def __init__(self, config: Dict):
        self.exporters = {
            # ... existing exporters
            "custom": CustomExporter()
        }
```

## Technology Stack

### Core Technologies
- **Language**: Python 3.8+
- **AI/LLM**: OpenAI GPT, Anthropic Claude
- **Data**: JSON, YAML for configuration
- **Export**: ReportLab (PDF), python-docx (Word)

### Dependencies
```
# Core
python >= 3.8

# AI Providers
openai >= 1.0.0
anthropic >= 0.3.0

# Export
reportlab >= 3.6.0
python-docx >= 0.8.11
markdown >= 3.4.0

# Utilities
pyyaml >= 6.0
pydantic >= 2.0.0
click >= 8.0.0

# Testing
pytest >= 7.0.0
pytest-cov >= 4.0.0
```

## Performance Considerations

### Caching Strategy
- Cache generated content by parameters hash
- TTL-based expiration (default 1 hour)
- LRU eviction when cache size limit reached
- Separate cache for templates

### Optimization
- Lazy loading of heavy dependencies
- Async operations for batch processing
- Connection pooling for AI providers
- Streaming responses for large content

### Scalability
- Stateless design for horizontal scaling
- External cache (Redis) support
- Queue-based processing for batch jobs
- Rate limiting for AI provider calls

## Security Considerations

### API Keys
- Store in environment variables or secure vault
- Never commit to version control
- Rotate regularly

### Input Validation
- Sanitize all user inputs
- Validate against schemas
- Limit input sizes

### Output Validation
- Check generated content for inappropriate material
- Validate against educational standards
- Content filtering options

## Testing Strategy

### Unit Tests
- Test individual generators
- Mock AI provider responses
- Validate parsing and formatting

### Integration Tests
- Test service layer coordination
- Validate end-to-end flows
- Test with real AI providers (limited)

### System Tests
- Performance benchmarks
- Load testing
- Export format validation

---

[← Back to Documentation Index](index.md)
