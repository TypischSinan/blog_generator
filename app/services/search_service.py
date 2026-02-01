from ddgs import DDGS
from typing import List, Dict
from app.core.config import settings

class SearchService:
    def search_related_articles(self, topic: str, max_results: int = 15) -> List[Dict]:
        """
        Searches for related articles using DuckDuckGo.
        """
        all_results = []
        seen_urls = set()
        
        # Build search queries
        clean_topic = " ".join(topic.split()[:7]).strip()
        search_queries = [clean_topic, settings.BASE_THEME]
        
        try:
            with DDGS() as ddgs:
                for query in search_queries:
                    print(f"DEBUG: Searching news for '{query}'...")
                    try:
                        results = list(ddgs.news(query, max_results=10))
                        print(f"DEBUG: Found {len(results)} news results.")
                        
                        for r in results:
                            # Use both 'url' (for news) and 'href' (for text)
                            url = r.get('url') or r.get('href')
                            if url and url not in seen_urls:
                                seen_urls.add(url)
                                all_results.append({
                                    "title": r.get('title', 'No Title'),
                                    "href": url,
                                    "body": r.get('body', r.get('snippet', ''))
                                })
                        
                        if len(all_results) >= 10:
                            break
                    except Exception as e:
                        print(f"DEBUG: Query '{query}' failed: {e}")
        except Exception as e:
            print(f"DEBUG: Search system error: {e}")
            
        print(f"✅ Aggregated {len(all_results)} unique external sources.")
        return all_results

search_service = SearchService()
