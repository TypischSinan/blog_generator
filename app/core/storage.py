import json
import os
from datetime import datetime
from typing import List, Optional, Dict
from app.core.config import settings

def save_article(article_data: Dict):
    """
    Saves an article as a JSON file in the storage directory.
    """
    filename = f"{article_data['id']}.json"
    filepath = os.path.join(settings.STORAGE_DIR, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(article_data, f, ensure_ascii=False, indent=4)
    return filepath

def get_all_articles() -> List[Dict]:
    """
    Retrieves all articles from the storage directory.
    """
    articles = []
    if not os.path.exists(settings.STORAGE_DIR):
        return articles
        
    for filename in os.listdir(settings.STORAGE_DIR):
        if filename.endswith(".json"):
            with open(os.path.join(settings.STORAGE_DIR, filename), 'r', encoding='utf-8') as f:
                articles.append(json.load(f))
    
    # Sort by date descending
    articles.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    return articles

def get_article_by_id(article_id: str) -> Optional[Dict]:
    """
    Retrieves a specific article by its ID.
    """
    filepath = os.path.join(settings.STORAGE_DIR, f"{article_id}.json")
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None
