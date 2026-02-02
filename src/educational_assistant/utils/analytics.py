"""
Analytics and Statistics Module
"""

from typing import Dict, List, Any
from datetime import datetime, timedelta
from collections import Counter


class AnalyticsEngine:
    """
    Engine for analyzing content generation patterns and usage statistics.
    """
    
    def __init__(self):
        self.history = []
    
    def add_event(self, event_type: str, metadata: Dict[str, Any]):
        """
        Add an event to the analytics history.
        
        Args:
            event_type: Type of event (generation, download, etc.)
            metadata: Additional event data
        """
        event = {
            "type": event_type,
            "timestamp": datetime.now(),
            "metadata": metadata
        }
        self.history.append(event)
    
    def get_content_type_breakdown(self) -> Dict[str, int]:
        """
        Get breakdown of content types generated.
        
        Returns:
            Dictionary with content type counts
        """
        types = [event["metadata"].get("content_type") for event in self.history 
                if event["type"] == "generation" and event["metadata"].get("content_type")]
        return dict(Counter(types))
    
    def get_daily_activity(self, days: int = 7) -> Dict[str, int]:
        """
        Get daily activity for the last N days.
        
        Args:
            days: Number of days to analyze
            
        Returns:
            Dictionary with date and count
        """
        cutoff = datetime.now() - timedelta(days=days)
        daily_counts = {}
        
        for event in self.history:
            if event["timestamp"] >= cutoff:
                date_key = event["timestamp"].strftime("%Y-%m-%d")
                daily_counts[date_key] = daily_counts.get(date_key, 0) + 1
        
        return daily_counts
    
    def get_total_generations(self) -> int:
        """
        Get total number of content generations.
        
        Returns:
            Total count
        """
        return sum(1 for event in self.history if event["type"] == "generation")
    
    def get_most_popular_subjects(self, limit: int = 5) -> List[tuple]:
        """
        Get most popular subjects.
        
        Args:
            limit: Number of results to return
            
        Returns:
            List of (subject, count) tuples
        """
        subjects = [event["metadata"].get("subject") for event in self.history 
                   if event["type"] == "generation" and event["metadata"].get("subject")]
        return Counter(subjects).most_common(limit)
    
    def get_average_generation_time(self) -> float:
        """
        Get average time taken for content generation.
        
        Returns:
            Average time in seconds
        """
        times = [event["metadata"].get("duration", 0) for event in self.history 
                if event["type"] == "generation" and event["metadata"].get("duration")]
        return sum(times) / len(times) if times else 0
    
    def export_stats(self) -> Dict[str, Any]:
        """
        Export comprehensive statistics.
        
        Returns:
            Dictionary with all statistics
        """
        return {
            "total_generations": self.get_total_generations(),
            "content_types": self.get_content_type_breakdown(),
            "daily_activity": self.get_daily_activity(7),
            "popular_subjects": self.get_most_popular_subjects(5),
            "avg_generation_time": self.get_average_generation_time(),
            "total_events": len(self.history)
        }
