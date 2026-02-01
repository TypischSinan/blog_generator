import feedparser
import urllib.parse
from typing import List
from app.services.text_service import text_service
from app.core.config import settings
from app.core.storage import get_all_articles

class TopicDiscoveryService:
    def _get_rss_lang_params(self):
        """
        Maps the language setting to Google News RSS parameters.
        """
        lang = settings.LANGUAGE.lower()
        if "german" in lang or lang == "de":
            return "de", "DE"
        if "english" in lang or lang == "en":
            return "en-US", "US"
        return "de", "DE" # Default

    def discover_new_topic(self) -> str:
        """
        Fetches latest news from Google News RSS and lets the LLM pick the best one.
        """
        hl, gl = self._get_rss_lang_params()
        query = urllib.parse.quote(settings.BASE_THEME)
        rss_url = f"https://news.google.com/rss/search?q={query}&hl={hl}&gl={gl}&ceid={gl}:{hl}"
        
        print(f"Fetching news from: {rss_url}")
        feed = feedparser.parse(rss_url)
        
        if not feed.entries:
            return f"Trends in {settings.BASE_THEME}" # Fallback
            
        # Filter for news from today
        from datetime import datetime, date
        today = date.today()
        
        headlines = []
        for entry in feed.entries:
            # Check if entry was published today
            if hasattr(entry, 'published_parsed'):
                published_date = date(*entry.published_parsed[:3])
                if published_date == today:
                    headlines.append(entry.title)
            
            if len(headlines) >= 15:
                break
                
        if not headlines:
            print("No news from today found, falling back to top headlines.")
            headlines = [entry.title for entry in feed.entries[:10]]
            
        headlines_text = "\n".join([f"- {h}" for h in headlines])
        
        previous_articles = ", ".join([a['title'] for a in get_all_articles()[:10]])
        
        prompt = f"""
        Context: You are managing a blog about '{settings.BASE_THEME}'.
        Task: Select the most interesting and relevant news headline from the list below to write a blog post about.
        
        Current News Headlines:
        {headlines_text}
        
        Rules:
        - It must be related to the base theme.
        - It MUST NOT be similar to these previous topics: {previous_articles}
        - Respond ONLY with the selected topic/headline, slightly rewritten for a blog title if necessary.
        - Respond in {settings.LANGUAGE}.
        """
        
        if text_service.provider == "groq":
            completion = text_service.client.chat.completions.create(
                model=text_service.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
            )
        else:
            completion = text_service.client.chat.completions.create(
                model=text_service.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
            )
            
        return completion.choices[0].message.content.strip().strip('"')

topic_discovery_service = TopicDiscoveryService()
