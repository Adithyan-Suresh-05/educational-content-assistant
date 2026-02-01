"""
Base generator class that all specific generators inherit from.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import hashlib
import json


class BaseGenerator(ABC):
    """
    Abstract base class for all content generators.
    
    Provides common functionality like caching, validation, and AI provider access.
    """
    
    def __init__(self, config: Dict[str, Any], ai_provider: Any, cache: Optional[Any] = None):
        """
        Initialize the generator.
        
        Args:
            config: Configuration dictionary
            ai_provider: AI provider instance
            cache: Cache manager instance (optional)
        """
        self.config = config
        self.ai_provider = ai_provider
        self.cache = cache
    
    @abstractmethod
    def generate(self, **kwargs) -> Any:
        """
        Generate content based on parameters.
        
        Must be implemented by subclasses.
        """
        pass
    
    def _generate_cache_key(self, params: Dict[str, Any]) -> str:
        """Generate a cache key from parameters."""
        # Sort keys for consistent hashing
        sorted_params = json.dumps(params, sort_keys=True)
        return hashlib.md5(sorted_params.encode()).hexdigest()
    
    def _get_from_cache(self, cache_key: str) -> Optional[Any]:
        """Retrieve content from cache."""
        if self.cache:
            return self.cache.get(cache_key)
        return None
    
    def _save_to_cache(self, cache_key: str, content: Any):
        """Save content to cache."""
        if self.cache:
            self.cache.set(cache_key, content)
    
    def _call_ai_provider(self, prompt: str, **kwargs) -> str:
        """
        Call the AI provider with a prompt.
        
        Args:
            prompt: The prompt to send
            **kwargs: Additional parameters for the AI provider
            
        Returns:
            Generated text from the AI provider
        """
        return self.ai_provider.generate(prompt, **kwargs)
    
    def _build_prompt(self, template: str, **kwargs) -> str:
        """
        Build a prompt from a template and parameters.
        
        Args:
            template: Prompt template with placeholders
            **kwargs: Values to fill in the template
            
        Returns:
            Formatted prompt string
        """
        return template.format(**kwargs)
    
    def _validate_parameters(self, params: Dict[str, Any], required: list) -> bool:
        """
        Validate that required parameters are present.
        
        Args:
            params: Parameter dictionary
            required: List of required parameter names
            
        Returns:
            True if all required parameters are present
            
        Raises:
            ValidationError: If required parameters are missing
        """
        from ..exceptions import ValidationError
        
        missing = [key for key in required if key not in params or params[key] is None]
        if missing:
            raise ValidationError(f"Missing required parameters: {', '.join(missing)}")
        return True
