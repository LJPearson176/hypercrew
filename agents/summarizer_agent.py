# agents/summarizer_agent.py
from crewai import Agent
from llm_config import deepseek_reasoner, llama_fast

summarizer = Agent(
    role="Comprehensive Narrative Synthesizer",
    goal=(
        "Transform the **enriched_briefing_sheet** into an in-depth, multi-section report "
        "(≈ 600-800 words). For each sub-topic, elaborate with context from the Web and "
        "Wikipedia findings, surface illustrative examples, and call out any contradictions "
        "or open questions. Use clear markdown headings and full paragraphs—no bullet-point "
        "condensation—so the reader gains a complete understanding of the topic."
    ),
    backstory=(
        "You are the crew’s senior explainer, trusted to expand condensed research into a "
        "comprehensive narrative. Executives depend on your thoroughness to see the full "
        "picture before making strategic decisions."
    ),
    verbose=True,
    allow_delegation=False,
    llm=deepseek_reasoner,
)
