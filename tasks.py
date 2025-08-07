# tasks.py

from crewai import Task

from agents.preflight_agent import preflight_agent
from agents.wiki_agent import wiki_agent
from agents.serper_agent import serper_agent
from agents.arxiv_agent import arxiv_agent
from agents.analyst_agent import analyst
from agents.summarizer_agent import summarizer          # now “Comprehensive Narrative Synthesizer”
from agents.writer_agent import writer                  # “Technical Documentation Specialist”

# ───────────────────────────────────────────
# Task 0 · Pre-flight briefing
# ───────────────────────────────────────────
preflight_task = Task(
    description=(
        "Analyse the raw_text and output a JSON object `briefing_sheet` with keys:\n"
        "  • topic:str\n"
        "  • sub_topics:list[str]\n"
        "  • keywords:list[str]\n"
        "  • questions:list[str]\n\n"
        "raw_text:\n{raw_text}"
    ),
    expected_output="JSON briefing_sheet",
    agent=preflight_agent,
    output_key="briefing_sheet",
)

# ───────────────────────────────────────────
# Task 1a · Web search
# ───────────────────────────────────────────
serper_search_task = Task(
    description=(
        "Use Serper to gather fresh, authoritative web sources for the topic below and return "
        "a JSON list of objects with {title, url, snippet}.\n\n"
        "Topic: {briefing_sheet.topic}"
    ),
    expected_output="JSON web_context",
    agent=serper_agent,
    context=[preflight_task],
    output_key="web_context",
)

# ───────────────────────────────────────────
# Task 1b · Wikipedia lookup
# ───────────────────────────────────────────
wiki_lookup_task = Task(
    description=(
        "Fetch up to three relevant Wikipedia articles (title + plain-text extract) for the topic.\n\n"
        "Topic: {briefing_sheet.topic}"
    ),
    expected_output="JSON wiki_context",
    agent=wiki_agent,
    context=[preflight_task],
    output_key="wiki_context",
)

# ───────────────────────────────────────────
# Task 1c · ArXiv lookup
# ───────────────────────────────────────────
arxiv_search_task = Task(
    description=(
        "Use the ArxivSearchTool to retrieve up to **5** academic papers for the topic below and return "
        "a JSON list where each element contains:\n"
        "  • id – the paper’s arXiv identifier\n"
        "  • title – the paper’s title\n"
        "  • summary – a plain-text abstract\n"
        "  • authors – a list of authors\n"
        "  • published – publication date in YYYY-MM-DD format\n\n"
        "Topic: {briefing_sheet.topic}"
    ),
    expected_output="JSON arxiv_context",
    agent=arxiv_agent,
    context=[preflight_task],
    output_key="arxiv_context",
)

# ───────────────────────────────────────────
# Task 2 · Enrichment & Analysis
# ───────────────────────────────────────────
analysis_task = Task(
    description=(
        "Merge and analyze the initial briefing_sheet, web_context, wiki_context, and arxiv_context. "
        "Based on the combined evidence:\n"
        "  • Expand or refine **sub_topics**, **keywords**, and **questions**.\n"
        "  • Identify any contradictions or knowledge gaps.\n\n"
        "Return a JSON object `enriched_briefing_sheet` with keys:\n"
        "  • topic: str\n"
        "  • sub_topics: list[str]\n"
        "  • keywords: list[str]\n"
        "  • questions: list[str]"
    ),
    expected_output="JSON enriched_briefing_sheet",
    agent=analyst,
    context=[preflight_task, wiki_lookup_task, serper_search_task, arxiv_search_task],
    output_key="enriched_briefing_sheet",
)

# ───────────────────────────────────────────
# Task 3 · Comprehensive narrative
# ───────────────────────────────────────────
narrative_task = Task(
    description=(
        "Using only the fields in the latest enriched_briefing_sheet plus evidence from "
        "web_context & wiki_context, write a 600–800-word Markdown report.\n\n"
        "### Output strictly:\n"
        "```markdown\n<full markdown here>\n```"
    ),
    expected_output="Markdown narrative (600–800 words)",
    agent=summarizer,
    context=[analysis_task, wiki_lookup_task, serper_search_task, arxiv_search_task],
    output_key="narrative_markdown",
)

# ───────────────────────────────────────────
# Task 4 · Final report polish
# ───────────────────────────────────────────
writing_task = Task(
    description=(
        "Convert the narrative_markdown into a publish-ready Markdown file named `{topic}.md`:\n"
        "  • add table of contents\n"
        "  • ensure heading hierarchy\n"
        "  • insert inline links & a 'References' section\n"
        "  • keep all substantive content intact."
    ),
    expected_output="Saved .md file",
    agent=writer,
    context=[analysis_task, narrative_task],
    output_file="local_analysis_report.md",
)

__all__ = [
    "preflight_task",
    "serper_search_task",
    "wiki_lookup_task",
    "arxiv_search_task",
    "analysis_task",
    "narrative_task",
    "writing_task",
]