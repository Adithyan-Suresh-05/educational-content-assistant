"""
Anthropic Provider - Integration with Claude models
"""

from typing import Dict, Any, Optional
import os


class AnthropicProvider:
    """
    Provider for Anthropic Claude models.
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize Anthropic provider.
        
        Args:
            config: Configuration dictionary with API key and model settings
        """
        self.config = config or {}
        self.api_key = self.config.get("api_key") or os.getenv("ANTHROPIC_API_KEY")
        self.model = self.config.get("model", "claude-3-sonnet-20240229")
        self.temperature = self.config.get("temperature", 0.7)
        self.max_tokens = self.config.get("max_tokens", 2000)
        
        if not self.api_key:
            raise ValueError("Anthropic API key not found. Set ANTHROPIC_API_KEY environment variable or pass in config.")
        
        try:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=self.api_key)
        except ImportError:
            raise ImportError("Anthropic package not installed. Install with: pip install anthropic")
    
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate content using Anthropic API.
        
        Args:
            prompt: The prompt to send to the API
            **kwargs: Additional parameters (temperature, max_tokens, etc.)
            
        Returns:
            Generated text content
        """
        temperature = kwargs.get("temperature", self.temperature)
        max_tokens = kwargs.get("max_tokens", self.max_tokens)
        model = kwargs.get("model", self.model)
        
        try:
            response = self.client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                system="You are an expert educational content creator.",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return response.content[0].text
        
        except Exception as e:
            raise Exception(f"Anthropic API error: {str(e)}")
    
    def test_connection(self) -> bool:
        """
        Test if the API connection is working.
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            self.generate("Test connection", max_tokens=10)
            return True
        except:
            return False
