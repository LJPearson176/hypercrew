
import requests
import xml.etree.ElementTree as ET
import json
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Optional, Union, Type

class ArxivSearchInput(BaseModel):
    query: str = Field(..., description="Search query for arXiv.")
    max_results: Optional[int] = Field(5, description="Maximum number of results to return.")

class ArxivSearchTool(BaseTool):
    name: str = "arxiv_search"
    description: str = "Searches arXiv for academic papers matching a query."
    base_url: str = "http://export.arxiv.org/api/query"
    args_schema: Type[BaseModel] = ArxivSearchInput

    def _run(self, query: Union[str, dict], max_results: Union[int, dict] = 5) -> str:
        # Unwrap nested dict arguments
        if isinstance(query, dict) and "description" in query:
            query = query["description"]
        if isinstance(max_results, dict) and "description" in max_results:
            try:
                max_results = int(max_results["description"])
            except (TypeError, ValueError):
                max_results = 5

        params = {
            "search_query": query,
            "max_results": max_results
        }
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        root = ET.fromstring(response.text)
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        papers = []
        for entry in root.findall("atom:entry", ns):
            paper = {
                "id": entry.find("atom:id", ns).text,
                "title": entry.find("atom:title", ns).text.strip(),
                "summary": entry.find("atom:summary", ns).text.strip(),
                "authors": [author.find("atom:name", ns).text for author in entry.findall("atom:author", ns)],
                "published": entry.find("atom:published", ns).text
            }
            papers.append(paper)
        return json.dumps(papers, ensure_ascii=False)

    def _arun(self, *args, **kwargs):
        raise NotImplementedError("Asynchronous execution not supported for arxiv_search.")
