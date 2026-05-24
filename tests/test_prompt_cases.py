from src.prompt_table import load_cases, render_markdown


def test_has_six_prompt_cases():
    cases = load_cases("data/prompt_cases.json")
    assert len(cases) == 6


def test_each_case_has_naive_and_guided_prompt():
    cases = load_cases("data/prompt_cases.json")
    for case in cases:
        assert case["naive_prompt"]
        assert case["guided_prompt"]
        assert case["working_instruction"] in case["guided_prompt"]
        assert len(case["expected_key_points"]) >= 3


def test_markdown_table_renders_all_cases():
    cases = load_cases("data/prompt_cases.json")
    markdown = render_markdown(cases)
    for case in cases:
        assert case["title"] in markdown
