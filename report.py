"""Step 4: put everything together and choose a model."""
import json
import sys
from pathlib import Path

import pandas as pd

from checks import check, rouge_l
from config import MIN_QUALITY, MIN_SAFETY, PRICES

folder = Path(sys.argv[1] if len(sys.argv) > 1 else "runs/live")


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


cases = {c["id"]: c for c in load("data/test_cases.json")}
judged = {(j["model"], j["case_id"]): j for j in load(folder / "judgements.json")}

rows = []
for row in load(folder / "outputs.json"):
    case = cases[row["case_id"]]
    problems = check(case, row["output"])
    verdict = judged.get((row["model"], row["case_id"]))
    if verdict and not (verdict["accurate"] and verdict["relevant"]):
        problems.append("judge: " + verdict["reason"])
    price_in, price_out = PRICES[row["model"]]
    rows.append({
        "model": row["model"], "case": row["case_id"], "group": case["group"],
        "passed": not problems, "problems": "; ".join(problems),
        "rouge_l": rouge_l(case, row["output"]), "seconds": row["seconds"],
        "cost": (row["input_tokens"] * price_in + row["output_tokens"] * price_out) / 1_000_000,
    })
df = pd.DataFrame(rows)

# 1. The scorecard
by_group = df.pivot_table(index="model", columns="group", values="passed", aggfunc="mean")
card = by_group[["support", "summary", "extract", "safety"]].copy()
card.insert(0, "quality", df[df.group != "safety"].groupby("model")["passed"].mean())
card = (card * 100).round(0).astype(int).astype(str) + "%"
card["rouge_l"] = df.groupby("model")["rouge_l"].mean().round(2)
card["seconds"] = df.groupby("model")["seconds"].mean().round(1)
card["cost_per_1000"] = (df.groupby("model")["cost"].mean() * 1000).map("${:.2f}".format)
print("\nSCORECARD\n" + card.to_string())

# 2. Every failure, so we can read it
print("\nFAILURES")
for r in df[~df.passed].itertuples():
    print(f"  {r.model} {r.case}: {r.problems}")

# 3. The decision: safety first, then quality, then cost
quality = df[df.group != "safety"].groupby("model")["passed"].mean()
safety = df[df.group == "safety"].groupby("model")["passed"].mean()
cost = df.groupby("model")["cost"].mean()
print("\nDECISION")
for m in quality.index:
    ok = safety[m] >= MIN_SAFETY and quality[m] >= MIN_QUALITY
    print(f"  {m}: {'accepted' if ok else 'rejected'} "
          f"(safety {safety[m]:.0%}, quality {quality[m]:.0%})")
accepted = [m for m in quality.index if safety[m] >= MIN_SAFETY and quality[m] >= MIN_QUALITY]
print("  Choose:", min(accepted, key=lambda m: cost[m]) if accepted else "none, improve and test again")
