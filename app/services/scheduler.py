import uuid
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from app.services.text_service import text_service
from app.services.image_service import image_service
from app.services.topic_discovery_service import topic_discovery_service
from app.core.storage import save_article
from app.core.config import settings

def generate_and_save_blog_task():
    """
    Background task to generate a new blog post.
    """
    print(f"Starting scheduled blog generation at {datetime.now()}")
    try:
        # 1. Discover a topic
        topic = topic_discovery_service.discover_new_topic()
        
        # 2. Research external sources
        from app.services.search_service import search_service
        print(f"Searching for external sources about topic: {topic}")
        external_sources = search_service.search_related_articles(topic)
        
        # 3. Generate content with external linking
        article_data = text_service.generate_article(topic, external_sources=external_sources)
        
        # 3. Generate image URL
        image_url = image_service.generate_image_url(article_data['keywords'])
        
        # 4. Prepare full record
        full_article = {{
            "id": str(uuid.uuid4()),
            "title": article_data['title'],
            "content": article_data['content'],
            "image_url": image_url,
            "topic": topic,
            "keywords": article_data['keywords'],
            "model_used": article_data['model'],
            "created_at": datetime.now().isoformat(),
            "base_theme": settings.BASE_THEME
        }}
        
        # 5. Save to disk
        save_article(full_article)
        print(f"Successfully generated and saved article: {{full_article['title']}}")
        return full_article
        
    except Exception as e:
        print(f"Error in scheduled task: {{e}}")
        return None

scheduler = BackgroundScheduler()

def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            generate_and_save_blog_task, 
            'interval', 
            hours=settings.GENERATION_INTERVAL_HOURS,
            id='blog_gen_job'
        )
        scheduler.start()
        print(f"Scheduler started. Generating every {{settings.GENERATION_INTERVAL_HOURS}} hours.")

def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown()
