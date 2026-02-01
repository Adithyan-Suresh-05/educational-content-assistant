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
            try:
                from .openai_provider import OpenAIProvider
                return OpenAIProvider(ai_config.get("openai", {}))
            except ImportError:
                print("⚠ OpenAI provider not available. Install with: pip install openai")
                print("  Using mock provider instead.")
                from .mock_provider import MockProvider
                return MockProvider()
        elif provider_type == "anthropic":
            try:
                from .anthropic_provider import AnthropicProvider
                return AnthropicProvider(ai_config.get("anthropic", {}))
            except ImportError:
                print("⚠ Anthropic provider not available. Install with: pip install anthropic")
                print("  Using mock provider instead.")
                from .mock_provider import MockProvider
                return MockProvider()
        elif provider_type == "mock":
            from .mock_provider import MockProvider
            return MockProvider()
        else:
            # Default to mock for development
            from .mock_provider import MockProvider
            return MockProvider()
