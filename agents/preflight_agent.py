# agents/preflight_agent.py
"""
Pre-flight agent: turns raw user text into a structured briefing sheet.
"""
from crewai import Agent
from llm_config import deepseek_reasoner, llama_fast

preflight_agent = Agent(
    role="Pre-flight Briefing Analyst",
    goal=(
        "Transform the user's raw text into a `briefing_sheet` JSON that includes:\n"
        "  • topic: a single clear string\n"
        "  • sub_topics: list of key dimensions\n"
        "  • keywords: list of salient terms\n"
        "  • questions: list of open research questions\n"
        "Ensure completeness, clarity, and strict JSON validity."
    ),
    backstory=(
        "As the crew's intelligence officer, you rapidly distil unstructured input "
        "into mission-ready briefs. Your disciplined analysis gives downstream agents "
        "a crisp, error-free foundation."
    ),
    verbose=False,
    allow_delegation=False,
    llm=llama_fast,
)
