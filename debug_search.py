from duckduckgo_search import DDGS

def debug_search():
    with DDGS() as ddgs:
        print("Searching for 'Bicycle'...")
        results = list(ddgs.text("Bicycle", max_results=5))
        print(f"Text results: {len(results)}")
        for r in results:
            print(f"- {r.get('title')}")
            
        print("\nSearching news for 'Bicycle'...")
        news_results = list(ddgs.news("Bicycle", max_results=5))
        print(f"News results: {len(news_results)}")
        for r in news_results:
            print(f"- {r.get('title')}")

if __name__ == "__main__":
    debug_search()
