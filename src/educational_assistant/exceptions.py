"""
Custom exceptions for the Educational Content Assistant.
"""


class EducationalAssistantError(Exception):
    """Base exception for all Educational Assistant errors."""
    pass


class GenerationError(EducationalAssistantError):
    """Raised when content generation fails."""
    pass


class ValidationError(EducationalAssistantError):
    """Raised when input or output validation fails."""
    pass


class ExportError(EducationalAssistantError):
    """Raised when content export fails."""
    pass


class ConfigurationError(EducationalAssistantError):
    """Raised when configuration is invalid or missing."""
    pass


class AIProviderError(EducationalAssistantError):
    """Raised when AI provider communication fails."""
    pass


class TemplateError(EducationalAssistantError):
    """Raised when template operations fail."""
    pass


class CacheError(EducationalAssistantError):
    """Raised when cache operations fail."""
    pass
