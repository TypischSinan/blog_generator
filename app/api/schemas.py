from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ArticleResponse(BaseModel):
    id: str
    title: str
    content: str
    image_url: str
    topic: str
    keywords: List[str]
    model_used: str
    created_at: str
    base_theme: str
