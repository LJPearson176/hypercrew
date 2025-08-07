# HyperCrew: AI-Powered Autonomous Research Agent

HyperCrew is an AI-powered autonomous research agent system. Its primary mission is to take a user-defined topic, perform a comprehensive, multi-source investigation, and generate a detailed, well-structured report.

## Current Capabilities

-   **Automated Research Workflow:** Orchestrates a multi-agent crew to handle distinct stages of the research process, from initial analysis to final report polishing.
-   **Multi-Source Information Gathering:** Collects data from general web searches (via Serper.dev), encyclopedic articles (Wikipedia), and academic papers (ArXiv).
-   **Intelligent Analysis:** Analyzes and synthesizes information from various sources to enrich the initial topic, identify key themes, and spot knowledge gaps.
-   **Automated Report Generation:** Generates a coherent narrative report in Markdown format based on the synthesized findings.
-   **Final Report Polishing:** Automatically formats the generated report with a table of contents, proper headings, and a list of references.

### Target Audience

This system is designed for researchers, analysts, students, and content creators who need to quickly gather and synthesize information on a specific topic. It solves the problem of manual, time-consuming research by automating the entire process from initial query to final report.

## Technical Stack

-   **Programming Language:** Python
-   **Core Framework:** `crewAI` for orchestrating the multi-agent system.
-   **LLM Orchestration:** `LangChain` (as `crewAI` is built upon it, and `langchain.tools.BaseTool` is used for custom tools).
-   **Local LLMs:**
    -   `Ollama` is used as the local LLM server.
    -   Models: `deepseek-r1:8b` (reasoning) and `llama3.2:latest` (speed).
-   **Key Libraries:**
    -   `pydantic`: For data validation in tool inputs.
    -   `requests` / `httpx`: For making robust HTTP requests to external APIs.
-   **Package Manager:** `pip`. Dependencies would typically be managed in a `requirements.txt` file.
-   **External Services & APIs:**
    -   **Serper.dev:** For live Google Search results.
    -   **Wikipedia API:** For fetching encyclopedic articles.
    -   **ArXiv API:** For retrieving academic papers.

## Architectural Diagrams

### Architectural File Hierarchy

This diagram shows the core application structure.

```mermaid
graph TD
    A(HyperCrew/)
    A --> B(agents/)
    B --> B1(preflight_agent.py)
    B --> B2(serper_agent.py)
    B --> B3(wiki_agent.py)
    B --> B4(arxiv_agent.py)
    B --> B5(analyst_agent.py)
    B --> B6(summarizer_agent.py)
    B --> B7(writer_agent.py)
    A --> C(tools/)
    C --> C1(serper_search_tool.py)
    C --> C2(wiki_search_tool.py)
    C --> C3(arxiv_search_tool.py)
    C --> C4(file_writer_tool.py)
    A --> D(run.py)
    A --> E(crew_setup.py)
    A --> F(tasks.py)
    A --> G(llm_config.py)
    A --> H(local_analysis_report.md)
```

### Component Interaction Graph

This graph illustrates the high-level data flow and interactions between the system's major components.

```mermaid
graph TD
    subgraph User
        A[User Input]
    end

    subgraph HyperCrew Application
        B(run.py) -- Triggers --> C{Crew Execution}
        C -- Uses --> D[Agents]
        C -- Executes --> E[Tasks]
        D -- Use --> F[Tools]
        D -- Use --> G[LLMs]
    end

    subgraph External Services
        F -- Interact with --> H(Serper.dev API)
        F -- Interact with --> I(Wikipedia API)
        F -- Interact with --> J(ArXiv API)
    end

    subgraph Local Services
        G -- Interact with --> K(Ollama Server)
    end

    subgraph Output
        L[Report.md]
    end

    A --> B
    C --> L
```

### Meticulous Sequence Chart: Report Generation

This sequence diagram details the entire workflow, from user input to the final generated report.

```mermaid
sequenceDiagram
    participant User
    participant CLI (run.py)
    participant Crew
    participant Preflight Agent
    participant Search Agents
    participant External APIs
    participant Analyst Agent
    participant Summarizer Agent
    participant Writer Agent
    participant Filesystem

    User->>CLI (run.py): Execute with text input
    CLI (run.py)->>Crew: run_analysis(user_text)
    Crew->>Preflight Agent: Execute preflight_task
    Preflight Agent-->>Crew: Return briefing_sheet

    par
        Crew->>Search Agents: Execute serper_search_task
        Search Agents->>External APIs: Query Serper.dev
        External APIs-->>Search Agents: Return web results
        Search Agents-->>Crew: Return web_context
    and
        Crew->>Search Agents: Execute wiki_lookup_task
        Search Agents->>External APIs: Query Wikipedia API
        External APIs-->>Search Agents: Return wiki articles
        Search Agents-->>Crew: Return wiki_context
    and
        Crew->>Search Agents: Execute arxiv_search_task
        Search Agents->>External APIs: Query ArXiv API
        External APIs-->>Search Agents: Return academic papers
        Search Agents-->>Crew: Return arxiv_context
    end

    Crew->>Analyst Agent: Execute analysis_task (with all contexts)
    Analyst Agent-->>Crew: Return enriched_briefing_sheet

    Crew->>Summarizer Agent: Execute narrative_task
    Summarizer Agent-->>Crew: Return narrative_markdown

    Crew->>Writer Agent: Execute writing_task
    Writer Agent->>Filesystem: Save final_report.md
    Writer Agent-->>Crew: Confirm file saved

    Crew-->>CLI (run.py): Return final report path/status
    CLI (run.py)-->>User: Display completion message & report
```

## Future Extension Options

1.  **Web-based UI and API:**
    -   **Suggestion:** Develop a simple web interface (e.g., using Flask or FastAPI) to allow users to submit topics and view reports without using the command line. An API would also allow for integration into other systems.
    -   **Rationale:** A UI would make the tool accessible to a wider, non-technical audience and enable programmatic use in larger content creation pipelines.

2.  **Configurable Agent Personas and Tools:**
    -   **Suggestion:** Allow users to define or select different "crews" with different agent roles and tools (e.g., a "financial analysis crew" with stock market APIs).
    -   **Rationale:** This would dramatically increase the versatility of the application, allowing it to be tailored to a wide variety of research and analysis tasks.

3.  **Support for More Data Sources:**
    -   **Suggestion:** Add tools for searching other data sources, such as social media (Twitter/X), news APIs (e.g., NewsAPI), or specific scientific databases (e.g., PubMed).
    -   **Rationale:** Broadening the available data sources would improve the depth and relevance of the generated reports for a wider range of topics.

4.  **Interactive Refinement Step:**
    -   **Suggestion:** After the initial analysis, pause the workflow to allow the user to review and approve or modify the research plan before the final report is written.
    -   **Rationale:** This would introduce a human-in-the-loop element, giving the user more control over the final output and ensuring it is closely aligned with their needs.

5.  **Fact-Checking and Citation Verification:**
    -   **Suggestion:** Implement a dedicated agent that cross-references claims made in the report against the collected sources and verifies citations.
    -   **Rationale:** This would significantly improve the reliability and trustworthiness of the generated reports, which is critical for any serious research tool.
