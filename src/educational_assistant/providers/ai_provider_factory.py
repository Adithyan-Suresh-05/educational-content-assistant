"""
AI Provider Factory - creates AI provider instances.
"""

from typing import Dict, Any
from ..exceptions import ConfigurationError


class AIProviderFactory:
    """
    Factory for creating AI provider instances.
    """
    
    @staticmethod
    def create(config: Dict[str, Any]):
        """
        Create an AI provider based on configuration.
        
        Args:
            config: Configuration dictionary
            
        Returns:
            AI provider instance
        """
        ai_config = config.get("ai_provider", {})
        provider_type = ai_config.get("provider", "mock")
        
        if provider_type == "openai":
            from .openai_provider import OpenAIProvider
            return OpenAIProvider(ai_config.get("openai", {}))
        elif provider_type == "anthropic":
            from .anthropic_provider import AnthropicProvider
            return AnthropicProvider(ai_config.get("anthropic", {}))
        elif provider_type == "mock":
            from .mock_provider import MockProvider
            return MockProvider()
        else:
            # Default to mock for development
            from .mock_provider import MockProvider
            return MockProvider()
