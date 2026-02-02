"""
Template Manager - Save and manage content templates
"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime


class TemplateManager:
    """
    Manages content templates for quick reuse.
    """
    
    def __init__(self, templates_dir: str = "./templates"):
        """
        Initialize template manager.
        
        Args:
            templates_dir: Directory to store templates
        """
        self.templates_dir = templates_dir
        os.makedirs(templates_dir, exist_ok=True)
    
    def save_template(self, name: str, content_type: str, data: Dict[str, Any], 
                     description: str = "") -> bool:
        """
        Save a content template.
        
        Args:
            name: Template name
            content_type: Type of content (lesson, quiz, etc.)
            data: Template data
            description: Optional description
            
        Returns:
            True if saved successfully
        """
        template = {
            "name": name,
            "type": content_type,
            "description": description,
            "data": data,
            "created_at": datetime.now().isoformat(),
            "version": "1.0"
        }
        
        filename = f"{content_type}_{name.replace(' ', '_')}.json"
        filepath = os.path.join(self.templates_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(template, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving template: {e}")
            return False
    
    def load_template(self, name: str, content_type: str) -> Optional[Dict[str, Any]]:
        """
        Load a template by name and type.
        
        Args:
            name: Template name
            content_type: Type of content
            
        Returns:
            Template data or None if not found
        """
        filename = f"{content_type}_{name.replace(' ', '_')}.json"
        filepath = os.path.join(self.templates_dir, filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                template = json.load(f)
            return template
        except FileNotFoundError:
            return None
        except Exception as e:
            print(f"Error loading template: {e}")
            return None
    
    def list_templates(self, content_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        List all available templates.
        
        Args:
            content_type: Optional filter by content type
            
        Returns:
            List of template metadata
        """
        templates = []
        
        try:
            for filename in os.listdir(self.templates_dir):
                if filename.endswith('.json'):
                    filepath = os.path.join(self.templates_dir, filename)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        template = json.load(f)
                    
                    if content_type is None or template.get("type") == content_type:
                        templates.append({
                            "name": template.get("name"),
                            "type": template.get("type"),
                            "description": template.get("description"),
                            "created_at": template.get("created_at")
                        })
        except Exception as e:
            print(f"Error listing templates: {e}")
        
        return templates
    
    def delete_template(self, name: str, content_type: str) -> bool:
        """
        Delete a template.
        
        Args:
            name: Template name
            content_type: Type of content
            
        Returns:
            True if deleted successfully
        """
        filename = f"{content_type}_{name.replace(' ', '_')}.json"
        filepath = os.path.join(self.templates_dir, filename)
        
        try:
            os.remove(filepath)
            return True
        except Exception as e:
            print(f"Error deleting template: {e}")
            return False
    
    def get_template_count(self) -> int:
        """
        Get total number of templates.
        
        Returns:
            Count of templates
        """
        try:
            return len([f for f in os.listdir(self.templates_dir) if f.endswith('.json')])
        except:
            return 0
