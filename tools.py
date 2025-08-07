from crewai_tools import FileWriterTool
import requests

class WikiSearchTool:
    """Query the English Wikipedia search API and return article titles."""
    def search(self, query: str, limit: int = 5) -> list[str]:
        url = "https://en.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": limit,
            "format": "json"
        }
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
        return [hit["title"] for hit in data["query"]["search"]]

file_writer_tool = FileWriterTool()
wiki_search_tool = WikiSearchTool()

available_tools = [
    file_writer_tool,
    wiki_search_tool,
]