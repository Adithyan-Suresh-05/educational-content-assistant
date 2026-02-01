"""
Cache manager - handles caching of generated content.
"""

import json
import hashlib
import time
from pathlib import Path
from typing import Any, Optional, Dict
import os


class CacheManager:
    """
    Manages caching of generated content.
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize cache manager.
        
        Args:
            config: Configuration dictionary
        """
        cache_config = config.get("cache", {})
        self.enabled = cache_config.get("enabled", True)
        self.ttl = cache_config.get("ttl", 3600)  # Time to live in seconds
        self.cache_dir = Path(cache_config.get("directory", "./cache"))
        
        if self.enabled:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def get(self, key: str) -> Optional[Any]:
        """
        Retrieve item from cache.
        
        Args:
            key: Cache key
            
        Returns:
            Cached item or None if not found/expired
        """
        if not self.enabled:
            return None
        
        cache_file = self.cache_dir / f"{key}.json"
        
        if not cache_file.exists():
            return None
        
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Check if expired
            if time.time() - data.get("timestamp", 0) > self.ttl:
                cache_file.unlink()  # Delete expired cache
                return None
            
            return data.get("content")
        
        except Exception:
            return None
    
    def set(self, key: str, content: Any):
        """
        Store item in cache.
        
        Args:
            key: Cache key
            content: Content to cache
        """
        if not self.enabled:
            return
        
        cache_file = self.cache_dir / f"{key}.json"
        
        try:
            # Convert content to dict if it has to_dict method
            if hasattr(content, 'to_dict'):
                content_data = content.to_dict()
            else:
                content_data = content
            
            data = {
                "timestamp": time.time(),
                "content": content_data
            }
            
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, default=str)
        
        except Exception as e:
            # Silently fail on cache errors
            pass
    
    def clear(self):
        """Clear all cached items."""
        if not self.enabled:
            return
        
        for cache_file in self.cache_dir.glob("*.json"):
            try:
                cache_file.unlink()
            except Exception:
                pass
    
    def invalidate(self, pattern: str):
        """
        Invalidate cache entries matching pattern.
        
        Args:
            pattern: Pattern to match cache keys
        """
        if not self.enabled:
            return
        
        for cache_file in self.cache_dir.glob(f"*{pattern}*.json"):
            try:
                cache_file.unlink()
            except Exception:
                pass
