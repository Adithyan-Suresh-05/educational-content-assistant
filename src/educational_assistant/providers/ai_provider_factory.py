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
        # Support both 'ai' and 'ai_provider' keys for backward compatibility
        ai_config = config.get("ai", config.get("ai_provider", {}))
        provider_type = ai_config.get("provider", "mock")
        
        if provider_type == "openai":
            try:
                from .openai_provider import OpenAIProvider
                return OpenAIProvider(ai_config.get("openai", {}))
            except (ImportError, ValueError) as e:
                print(f"⚠ OpenAI provider error: {str(e)}")
                print("  Using mock provider instead.")
                from .mock_provider import MockProvider
                return MockProvider()
        elif provider_type == "anthropic":
            try:
                from .anthropic_provider import AnthropicProvider
                return AnthropicProvider(ai_config.get("anthropic", {}))
            except (ImportError, ValueError) as e:
                print(f"⚠ Anthropic provider error: {str(e)}")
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
