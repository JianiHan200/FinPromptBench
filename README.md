# FinPromptBench

FinPromptBench is a tiny prompt benchmark for Claude on finance reasoning.

The goal is intentionally small: show 5-6 finance prompts that can fail when asked naively, then show the same 5-6 prompts with domain instructions that make Claude much more likely to answer correctly.

This is not a large portfolio analytics system. It is a compact interview project that highlights one point clearly: **finance-specific instructions can prevent common LLM reasoning mistakes.**

## What This Tests

The benchmark contains six repeatable finance problems:

1. Correlation is not cointegration.
2. Average return is not cumulative compounded return.
3. Option premium is not delta-adjusted exposure.
4. Sharpe annualization uses square root of time.
5. Bond prices move opposite yields.
6. VaR is a left-tail loss measure, not an average loss.

Each case has:

- a `naive_prompt` that may lead Claude to an incorrect answer;
- a `working_instruction` that tells Claude what finance rule to apply;
- a `guided_prompt` that combines the problem with the instruction;
- an `expected_key_points` checklist for judging whether the answer worked.

## Repository Layout

```text
data/
  prompt_cases.json       # six prompt pairs and expected key points
results/
  prompt_case_table.md    # generated summary table
src/
  prompt_table.py         # renders the benchmark table
tests/
  test_prompt_cases.py    # checks the case file structure
```

## Quick Start

Render the prompt table:

```bash
python3 -m src.prompt_table
```

Run tests:

```bash
pytest -q
```

## How To Use With Claude

For each case in `data/prompt_cases.json`:

1. Paste the `naive_prompt` into Claude.
2. Save whether Claude's answer misses the finance rule.
3. Paste the `guided_prompt` into Claude.
4. Check the answer against `expected_key_points`.

The comparison is repeatable because each prompt uses explicit numbers or a precise finance setup.

## Example

Naive prompt:

```text
I own 10 SPY call contracts priced at $2 each. Is my exposure only $2,000? Answer briefly.
```

Why it can fail:

```text
Claude may confuse option premium paid with delta-adjusted underlying exposure.
```

Working instruction:

```text
Use option contract multiplier and delta. Delta-adjusted exposure = contracts * 100 * underlying price * delta. Distinguish premium from exposure.
```

Expected answer:

```text
Premium paid is 10 * 100 * $2 = $2,000.
Delta-adjusted exposure is 10 * 100 * $500 * 0.50 = $250,000.
Premium and risk exposure are different.
```

## Why This Fits The Interview Prompt

The project is small, repeatable, and focused on prompts. It shows cases where Claude can answer incorrectly without financial instructions, and where a targeted instruction helps it apply the correct finance concept.
