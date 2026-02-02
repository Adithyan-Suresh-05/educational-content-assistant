"""
Batch Processor - Generate multiple content items at once
"""

from typing import List, Dict, Any, Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


class BatchProcessor:
    """
    Processes multiple content generation requests in parallel.
    """
    
    def __init__(self, max_workers: int = 3):
        """
        Initialize batch processor.
        
        Args:
            max_workers: Maximum number of parallel workers
        """
        self.max_workers = max_workers
    
    def process_batch(self, 
                     items: List[Dict[str, Any]], 
                     generation_func: Callable,
                     progress_callback: Callable = None) -> List[Dict[str, Any]]:
        """
        Process a batch of generation requests.
        
        Args:
            items: List of generation parameters
            generation_func: Function to call for each item
            progress_callback: Optional callback for progress updates
            
        Returns:
            List of results with success/error status
        """
        results = []
        total = len(items)
        completed = 0
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit all tasks
            future_to_item = {
                executor.submit(self._safe_generate, generation_func, item): item 
                for item in items
            }
            
            # Process completed tasks
            for future in as_completed(future_to_item):
                item = future_to_item[future]
                completed += 1
                
                try:
                    result = future.result()
                    results.append({
                        "status": "success",
                        "item": item,
                        "content": result,
                        "index": completed
                    })
                except Exception as e:
                    results.append({
                        "status": "error",
                        "item": item,
                        "error": str(e),
                        "index": completed
                    })
                
                # Call progress callback
                if progress_callback:
                    progress_callback(completed, total)
        
        return results
    
    def _safe_generate(self, func: Callable, params: Dict[str, Any]) -> Any:
        """
        Safely execute generation function with error handling.
        
        Args:
            func: Generation function
            params: Parameters to pass
            
        Returns:
            Generated content
        """
        try:
            return func(**params)
        except Exception as e:
            raise Exception(f"Generation failed: {str(e)}")
    
    def generate_variations(self,
                          base_params: Dict[str, Any],
                          variations: List[Dict[str, Any]],
                          generation_func: Callable) -> List[Dict[str, Any]]:
        """
        Generate multiple variations of content with different parameters.
        
        Args:
            base_params: Base parameters for all generations
            variations: List of parameter modifications for each variation
            generation_func: Function to call for generation
            
        Returns:
            List of generated variations
        """
        items = []
        for variation in variations:
            params = {**base_params, **variation}
            items.append(params)
        
        return self.process_batch(items, generation_func)
    
    def estimate_time(self, num_items: int, avg_time_per_item: float) -> float:
        """
        Estimate total processing time for batch.
        
        Args:
            num_items: Number of items to process
            avg_time_per_item: Average time per item in seconds
            
        Returns:
            Estimated total time in seconds
        """
        parallel_batches = (num_items + self.max_workers - 1) // self.max_workers
        return parallel_batches * avg_time_per_item
