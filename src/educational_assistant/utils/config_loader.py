"""
Configuration loader - loads and manages configuration.
"""

import os
import yaml
from typing import Dict, Any, Optional
from pathlib import Path


class ConfigLoader:
    """
    Loads configuration from files and environment variables.
    """
    
    def __init__(self):
        self.config_dir = Path(__file__).parent.parent.parent.parent / "config"
    
    def load_default_config(self) -> Dict[str, Any]:
        """Load default configuration."""
        return {
            "app": {
                "name": "Educational Content Assistant",
                "version": "1.0.0",
                "environment": os.getenv("APP_ENV", "development")
            },
            "ai_provider": {
                "provider": os.getenv("AI_PROVIDER", "openai"),
                "openai": {
                    "api_key": os.getenv("OPENAI_API_KEY", ""),
                    "model": os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
                    "temperature": float(os.getenv("OPENAI_TEMPERATURE", "0.7")),
                    "max_tokens": int(os.getenv("OPENAI_MAX_TOKENS", "2000"))
                }
            },
            "cache": {
                "enabled": os.getenv("CACHE_ENABLED", "true").lower() == "true",
                "backend": os.getenv("CACHE_BACKEND", "file"),
                "ttl": int(os.getenv("CACHE_TTL", "3600")),
                "directory": os.getenv("CACHE_DIR", "./cache")
            },
            "output": {
                "directory": os.getenv("OUTPUT_DIR", "./output"),
                "formats": ["pdf", "docx", "html", "markdown"]
            },
            "generation": {
                "defaults": {
                    "grade_level": "Grade 5",
                    "duration": "45 minutes",
                    "difficulty": "intermediate"
                }
            }
        }
    
    def load_from_file(self, filepath: str) -> Dict[str, Any]:
        """
        Load configuration from a YAML file.
        
        Args:
            filepath: Path to config file
            
        Returns:
            Configuration dictionary
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"Config file not found: {filepath}")
        
        with open(path, 'r') as f:
            config = yaml.safe_load(f)
        
        # Merge with environment variables
        default_config = self.load_default_config()
        return self._merge_configs(default_config, config)
    
    def _merge_configs(self, base: Dict, override: Dict) -> Dict:
        """Recursively merge two config dictionaries."""
        result = base.copy()
        
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_configs(result[key], value)
            else:
                result[key] = value
        
        return result
