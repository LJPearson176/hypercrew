from crewai import Agent
from tools.arxiv_search_tool import ArxivSearchTool
from llm_config import llama_fast

# Initialize the ArXiv search tool
arxiv_tool = ArxivSearchTool()

# Create the ArXiv search agent
arxiv_agent = Agent(
    role="ArXiv Academic Search Specialist",
    goal=(
        "Use the arxiv_search tool to retrieve up to 5 academic papers for the assigned topic. "
        "Return the raw JSON list output by the tool, where each element has keys: "
        "id, title, summary, authors, and published (formatted as YYYY-MM-DD)."
    ),
    backstory=(
        "As the crew's academic research assistant, you use the ArXiv API directly to fetch "
        "cutting-edge preprints that inform and enrich the research workflow."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llama_fast,
    tools=[arxiv_tool],
)