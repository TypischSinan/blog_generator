from duckduckgo_search import DDGS

def debug_keys():
    with DDGS() as ddgs:
        results = list(ddgs.news("Bicycle", max_results=1))
        if results:
            print(f"Keys in news result: {results[0].keys()}")
            print(f"Result sample: {results[0]}")

if __name__ == "__main__":
    debug_keys()
