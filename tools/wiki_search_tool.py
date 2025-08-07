from langchain.tools import BaseTool, Tool
from pydantic import BaseModel, Field
from typing import Type, List, Dict, Optional
import requests
import json

class WikiSearchInput(BaseModel):
    query: str = Field(..., description="Search query for Wikipedia.")
    limit: Optional[int] = Field(5, description="Number of results to return.")

class WikiSearchTool(BaseTool):
    name: str = "WikipediaSearch"
    description: str = (
        "Searches Wikipedia and returns the top article titles and extracts for a given query."
    )
    args_schema: Type[BaseModel] = WikiSearchInput

    def _run(self, query: str, limit: Optional[int] = 3) -> str:
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": limit,
            "format": "json"
        }
        resp = requests.get(search_url, params=search_params)
        resp.raise_for_status()
        search_data = resp.json()

        hits = search_data.get("query", {}).get("search", [])
        if not hits:
            return "[]"

        page_ids = [str(hit["pageid"]) for hit in hits]

        detail_params = {
            "action": "query",
            "pageids": "|".join(page_ids),
            "prop": "extracts",
            "explaintext": 1,
            "exintro": 0,
            "format": "json"
        }
        detail_resp = requests.get(search_url, params=detail_params)
        detail_resp.raise_for_status()
        detail_data = detail_resp.json()
        pages = detail_data.get("query", {}).get("pages", {})

        results: List[Dict[str, str]] = []
        for hit in hits:
            pageid = str(hit["pageid"])
            page_info = pages.get(pageid, {})
            extract = page_info.get("extract", "").strip()
            results.append({"title": hit["title"], "extract": extract})

        return json.dumps(results, indent=2)

    async def _arun(self, **kwargs) -> str:
        raise NotImplementedError("Async not implemented.")
