"""Step 5: can we trust the judge? Compare it with human labels."""
import json
import sys
from pathlib import Path

import pandas as pd

folder = Path(sys.argv[1] if len(sys.argv) > 1 else "runs/live")
human = pd.read_csv(folder / "human_labels.csv", encoding="utf-8-sig", keep_default_na=False)
judge = pd.DataFrame(json.loads((folder / "judgements.json").read_text(encoding="utf-8")))
judge["judge"] = (judge["accurate"] & judge["relevant"]).map({True: "pass", False: "fail"})

human["human"] = human["human"].str.strip().str.lower()
human = human[human["human"].isin(["pass", "fail"])]      # skip rows you left empty

both = human.merge(judge, on=["model", "case_id"])
same = both["human"] == both["judge"]
print(f"Agreement: {same.sum()} of {len(both)} = {same.mean():.0%}")

lazy = (both["human"] == "pass").mean()
print(f"A lazy judge that always says pass would get: {lazy:.0%}")

bad = both[both["human"] == "fail"]
print(f"Bad answers the judge caught: {(bad['judge'] == 'fail').sum()} of {len(bad)}")

print("\nRead these by hand:")
for r in both[~same].itertuples():
    print(f"  {r.model} {r.case_id}: human={r.human}, judge={r.judge}. Human note: {r.note}")
