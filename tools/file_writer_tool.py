"""
File‑writer tool compatible with CrewAI / LangChain BaseTool interface.
Allows an agent to save markdown (or any text) to the local filesystem.

Expected input to `_run`:
    A JSON string like {"file_name": "report.md", "content": "# My Report\n..."}
It returns the absolute path of the written file.
"""

import json
import os
from langchain.tools import BaseTool

class FileWriterTool(BaseTool):
    # Annotated attributes for Pydantic v2 compatibility
    name: str = "file_writer_tool"
    description: str = (
        "Write text content to a local file. "
        "Input must be a JSON string with keys 'file_name' and 'content'."
    )

    def _run(self, json_input: str) -> str:  # synchronous
        data = json.loads(json_input)
        file_name = data.get("file_name", "report.md")
        content = data.get("content", "")

        # Ensure directory exists
        os.makedirs(os.path.dirname(file_name) or ".", exist_ok=True)

        with open(file_name, "w", encoding="utf-8") as fh:
            fh.write(content)
        return os.path.abspath(file_name)

    async def _arun(self, *args, **kwargs):
        raise NotImplementedError("Async not supported for FileWriterTool.")

# Instantiate so other modules can import a ready‑to‑use tool
file_writer_tool = FileWriterTool()
