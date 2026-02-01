import os
import sys
import json
from datetime import datetime

# Add the current directory to sys.path to import from 'app'
sys.path.append(os.getcwd())

from app.services.text_service import text_service
from app.services.image_service import image_service
from app.services.topic_discovery_service import topic_discovery_service
from app.core.storage import save_article
from app.core.config import settings

def test_single_generation():
    """
    Test script that performs the full 'Discovery -> Generation' cycle once.
    """
    print("🚀 Starting full test generation cycle...")
    print(f"📡 Base Theme: {settings.BASE_THEME}")
    
    try:
        # 1. Topic Discovery (Recherche)
        print("⏳ Step 1: Discovering a new topic based on theme and news...")
        test_topic = topic_discovery_service.discover_new_topic()
        print(f"✅ Discovered Topic: {test_topic}")
        
        # 2. External Research (DuckDuckGo)
        from app.services.search_service import search_service
        print("⏳ Step 2: Searching for external sources for research and linking...")
        sources = search_service.search_related_articles(test_topic)
        print(f"✅ Found {len(sources)} external sources.")
        
        # 3. Generate Content
        print("⏳ Step 3: Generating text content with organic external links...")
        article_data = text_service.generate_article(test_topic, external_sources=sources)
        print(f"✅ Generated Title: {article_data['title']}")
        
        # 3. Generate Image URL
        print("⏳ Step 3: Generating image URL...")
        image_url = image_service.generate_image_url(article_data['keywords'])
        print(f"✅ Image URL: {image_url}")
        
        # 4. Create full object with dummy ID
        full_article = {
            "id": "manual-test-run",
            "title": article_data['title'],
            "content": article_data['content'],
            "image_url": image_url,
            "topic": test_topic,
            "keywords": article_data['keywords'],
            "model_used": article_data['model'],
            "created_at": datetime.now().isoformat(),
            "base_theme": settings.BASE_THEME
        }
        
        # 4. Save
        save_article(full_article)
        print(f"✅ Article saved as 'manual-test-run.json'")
        print(f"✨ Success! Title: {full_article['title']}")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_single_generation()
