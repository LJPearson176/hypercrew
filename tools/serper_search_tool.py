"""
Serper.dev Google Search Tool
-----------------------------
• Compatible with LangChain / CrewAI (BaseTool + args_schema).
• Reads API key from the SERPER_API_KEY environment variable *at runtime*.
"""

import os
import requests
from typing import List, Dict
from langchain.tools import BaseTool
from pydantic import BaseModel, Field, ValidationError


class SerperSearchInput(BaseModel):
    """Schema for the tool's single argument."""
    query: str = Field(..., description="Google search query string")


class SerperSearchTool(BaseTool):
    name: str = "serper_search_tool"
    description: str = (
        "Use this tool to perform a live Google search via Serper.dev. "
        "Input is a plain text search query. "
        "Returns up to five results (title, link, snippet)."
    )
    args_schema: type[BaseModel] = SerperSearchInput

    def _run(self, query: str) -> List[Dict[str, str]]:
        """Synchronously query Serper.dev and return parsed organic results."""
        api_key = os.getenv("SERPER_API_KEY")
        if not api_key:
            raise RuntimeError(
                "SERPER_API_KEY env var not set. "
                "Export it before running the agent."
            )

        endpoint = "https://google.serper.dev/search"
        headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}
        payload = {"q": query, "num": 3}

        try:
            response = requests.post(
                endpoint, json=payload, headers=headers, timeout=15
            )
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as exc:
            raise RuntimeError(f"Serper request failed: {exc}") from exc
        except ValueError:
            raise RuntimeError("Invalid JSON returned from Serper.dev")

        organic = data.get("organic", []) or []
        results: List[Dict[str, str]] = []
        for item in organic[:3]:
            results.append(
                {
                    "title": item.get("title", ""),
                    "link": item.get("link", ""),
                    "snippet": item.get("snippet", ""),
                }
            )

        return results

    async def _arun(self, *args, **kwargs):
        """Serper.dev does not offer an async endpoint; fall back to sync."""
        return self._run(*args, **kwargs)