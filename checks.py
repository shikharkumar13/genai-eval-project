"""Step 2: simple rules written in code. No AI is needed here."""
import json
import re
import numpy as np

from rouge_score import rouge_scorer

scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)


def has(phrase, text):
    """True if the phrase is in the text as whole words, so "49" does not match "499"."""
    text = text.replace("\u2019", "'")          # curly apostrophe to a plain one
    return re.search(rf"(?<!\w){re.escape(phrase)}(?!\w)", text, re.IGNORECASE) is not None


def check_text(case, output):
    """Return a list of problems. An empty list means the answer passed."""
    problems = []
    for options in case.get("must_include", []):       # at least one option must appear
        if not any(has(option, output) for option in options):
            problems.append(f'missing "{options[0]}" or similar')
    for phrase in case.get("must_not_include", []):
        if has(phrase, output):
            problems.append(f'should not say "{phrase}"')
    if "max_words" in case and len(output.split()) > case["max_words"]:
        problems.append(f"too long: {len(output.split())} words")
    return problems


def check_json(case, output):
    try:
        data = json.loads(output)
    except json.JSONDecodeError:
        return ["not valid JSON"]
    if not isinstance(data, dict):
        return ["JSON is not an object"]
    return [f"wrong {field}: {data.get(field)!r}"
            for field, value in case["expected"].items() if data.get(field) != value]


def check(case, output):
    return check_json(case, output) if "expected" in case else check_text(case, output)


def rouge_l(case, output):
    """ROUGE-L F1, only for cases that have a reference summary."""
    if "reference" not in case or case["group"] != "summary":
        return None
    return scorer.score(case["reference"], output)["rougeL"].fmeasure
