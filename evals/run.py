"""Asks the real model about each demo deployment and compares its answer with the known fault.

Needs the demo cluster, Qdrant with the runbooks loaded, and an API key:  uv run python evals/run.py
"""

import sys
from concurrent.futures import ThreadPoolExecutor

from opspilot.api import default_agent, run

# question -> (expected category, text the evidence must contain, expected runbook)
CASES = {
    "Why is storefront not starting?": ("image_pull", "does-not-exist", "image-pull.md"),
    "Why does payments-api keep restarting?": ("crash_loop", "DATABASE_URL", "crash-loop.md"),
    "What is wrong with report-worker?": ("out_of_memory", "OOMKilled", "out-of-memory.md"),
    "Is catalog healthy?": ("healthy", "1/1", None),
}


def ask(question: str) -> tuple[list[str], dict]:
    events = list(run(default_agent(), question))
    return [e["tool"] for e in events if e["type"] == "step"], events[-1].get("report") or {}


def main() -> int:
    default_agent()  # build it once, before the threads share it
    with ThreadPoolExecutor() as pool:
        answers = list(pool.map(ask, CASES))
    failures = 0
    for (question, (category, quote, runbook)), (steps, report) in zip(CASES.items(), answers, strict=True):
        quotes = [e["quote"] for e in report.get("evidence", [])]
        checks = {
            "category": report.get("category") == category,
            "evidence": any(quote in q for q in quotes),
            "runbook": runbook is None or runbook in report.get("runbooks", []),
        }
        failures += not all(checks.values())
        print(question, *(f"{name}={'ok' if passed else 'WRONG'}" for name, passed in checks.items()))
        print(f"  answer:   {report.get('category')} ({report.get('confidence')}): {report.get('summary')}")
        print(f"  tools:    {', '.join(steps)}")
        for q in quotes:
            print(f"  evidence: {q}")
    print(f"{len(CASES) - failures}/{len(CASES)} correct")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
