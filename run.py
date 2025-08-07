import json
import argparse
import sys
from crewai import Task
from agents.preflight_agent import preflight_agent
from crew_setup import run_analysis

# ───────────────────────────────────────────
# Helper function executed by the Task
# ───────────────────────────────────────────
def preflight_run(raw_text: str) -> str:
    """Invoke the Pre‑flight agent to produce a briefing sheet."""
    prompt = (
        "Read the following raw_text and output briefing_sheet JSON with keys: "
        "topic, sub_topics, keywords, questions.\n\n"
        f"raw_text:\n{raw_text}"
    )
    result = preflight_agent(prompt)
    # Ensure valid JSON string is returned
    try:
        json.loads(result)
    except json.JSONDecodeError:
        # Wrap plain text in JSON for safety
        result = json.dumps({"topic": result.strip(), "sub_topics": [], "keywords": [], "questions": []})
    return result

def preflight_task():
    return Task(
        name="preflight",
        description=(
            "Analyse raw_text and output **briefing_sheet** as JSON with keys:\n"
            "  - topic: str\n"
            "  - sub_topics: list[str]\n"
            "  - keywords: list[str]\n"
            "  - questions: list[str]"
        ),
        inputs=["raw_text"],
        outputs=["briefing_sheet"],
        run=preflight_run,
    )

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run the HyperCrew pipeline on arbitrary user input."
    )
    parser.add_argument(
        "-f",
        "--file",
        help="Path to a text file containing the input text. "
             "If omitted, the program will read from stdin.",
    )
    args = parser.parse_args()

    # ── Read user text ────────────────────────────────────────────────
    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            user_text = fh.read().strip()
    else:
        print(
            "Enter/paste your input text "
            "(finish with Ctrl-D on *nix / Ctrl-Z on Windows):"
        )
        user_text = sys.stdin.read().strip()

    if not user_text:
        print("No input provided; exiting.")
        sys.exit(1)

    # ── Launch crew ───────────────────────────────────────────────────
    report = run_analysis(user_text)

    # ── Display result ────────────────────────────────────────────────
    print("\n\n########################")
    print("## Crew Execution Finished")
    print("########################\n")
    print("Final Report:")
    print(report)