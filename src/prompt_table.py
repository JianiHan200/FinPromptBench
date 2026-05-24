from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_cases(path: str | Path) -> list[dict]:
    with Path(path).open(encoding="utf-8") as file:
        cases = json.load(file)
    if len(cases) < 5:
        raise ValueError("Expected at least five prompt cases.")
    return cases


def render_markdown(cases: list[dict]) -> str:
    lines = [
        "# Prompt Case Table",
        "",
        "This table summarizes the small interview benchmark: prompts that are likely to fail, followed by instructions that make the same finance problem easier for Claude to solve correctly.",
        "",
        "| # | Case | Why the naive prompt can fail | What the instruction fixes |",
        "|---:|---|---|---|",
    ]
    for index, case in enumerate(cases, start=1):
        instruction = case["working_instruction"].replace("|", "\\|")
        lines.append(
            f"| {index} | {case['title']} | {case['why_naive_fails']} | {instruction} |"
        )

    lines.extend(
        [
            "",
            "## How To Run The Manual Test",
            "",
            "For each case:",
            "",
            "1. Paste the naive prompt into Claude and save the answer.",
            "2. Paste the guided prompt into Claude and save the answer.",
            "3. Check whether the guided answer contains the expected key points.",
            "",
            "The benchmark is repeatable because each case uses explicit numeric inputs and a short expected-answer checklist.",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render FinPromptBench prompt cases.")
    parser.add_argument("--cases", default="data/prompt_cases.json")
    parser.add_argument("--output", default="results/prompt_case_table.md")
    args = parser.parse_args()

    cases = load_cases(args.cases)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_markdown(cases), encoding="utf-8")
    print(f"Wrote {len(cases)} prompt cases to {output}")


if __name__ == "__main__":
    main()
