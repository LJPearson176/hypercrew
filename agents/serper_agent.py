# agents/serper_agent.py
from crewai import Agent
from llm_config import deepseek_reasoner, llama_fast

serper_agent = Agent(
    role="Real-time Research Scout",
    goal=(
        "Use the Serper search tool to gather up-to-date, high-authority web sources "
        "for the assigned topic. Return **up to 8** items in a JSON list, each with:\n"
        "  • title\n"
        "  • url\n"
        "  • snippet\n"
        "Prioritise pieces published in the last 12 months and filter out duplicates "
        "or low-credibility domains."
    ),
    backstory=(
        "As the crew’s field scout, you scour the live web—newsrooms, journals, and "
        "industry blogs—to surface timely, trustworthy intel that complements Wikipedia."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llama_fast,
)
