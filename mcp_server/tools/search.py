# Nexus/mcp_server/tools/search.py
from ddgs import DDGS

def web_search(query: str, max_results: int = 3) -> str:
    """Performs a live DuckDuckGo web search and returns formatted text results."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            if not results:
                return f"No web search results found for query: '{query}'"
            
            formatted_output = []
            for idx, r in enumerate(results, start=1):
                formatted_output.append(
                    f"[{idx}] {r.get('title', 'No Title')}\n"
                    f"    URL: {r.get('href', 'N/A')}\n"
                    f"    Snippet: {r.get('body', 'No Content')}"
                )
            return "\n\n".join(formatted_output)
            
    except Exception as e:
        return f"Error executing web search: {str(e)}"