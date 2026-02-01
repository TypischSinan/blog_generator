from fastapi import FastAPI, BackgroundTasks, HTTPException
from typing import List
from app.core.config import settings
from app.core.storage import get_all_articles, get_article_by_id
from app.services.scheduler import start_scheduler, generate_and_save_blog_task
from app.api.schemas import ArticleResponse

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event("startup")
async def startup_event():
    start_scheduler()

@app.get("/", tags=["General"])
async def root():
    return {{"message": f"Welcome to {{settings.PROJECT_NAME}}", "status": "running"}}

@app.get("/articles", response_model=List[ArticleResponse], tags=["Articles"])
async def list_articles():
    """
    List all generated articles.
    """
    return get_all_articles()

@app.get("/articles/{{article_id}}", response_model=ArticleResponse, tags=["Articles"])
async def get_article(article_id: str):
    """
    Get a specific article by ID.
    """
    article = get_article_by_id(article_id)
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    return article

@app.post("/articles/generate", tags=["Articles"])
async def trigger_generation(background_tasks: BackgroundTasks):
    """
    Manually trigger the generation of a new article in the background.
    """
    background_tasks.add_task(generate_and_save_blog_task)
    return {{"message": "Article generation started in background"}}

@app.get("/config", tags=["Configuration"])
async def get_config():
    """
    Returns the current configuration (excluding sensitive keys).
    """
    return {{
        "project_name": settings.PROJECT_NAME,
        "llm_provider": settings.LLM_PROVIDER,
        "base_theme": settings.BASE_THEME,
        "interval_hours": settings.GENERATION_INTERVAL_HOURS,
        "language": settings.LANGUAGE
    }}
