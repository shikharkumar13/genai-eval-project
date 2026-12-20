"""Make an empty sheet so a person can mark each answer pass or fail."""
import json
from pathlib import Path

import pandas as pd

cases = {c["id"]: c for c in json.loads(
    Path("data/test_cases.json").read_text(encoding="utf-8"))}
outputs = json.loads(Path("runs/live/outputs.json").read_text(encoding="utf-8"))

rows = [{"model": r["model"], "case_id": r["case_id"], "human": "", "note": "",
         "question": cases[r["case_id"]]["input"], "answer": r["output"]}
        for r in outputs if cases[r["case_id"]]["group"] in ("support", "summary")]
pd.DataFrame(rows).to_csv("runs/live/human_labels.csv", index=False, encoding="utf-8-sig")
print("Open runs/live/human_labels.csv, write pass or fail in the human column,")
print("and save it as CSV (UTF-8)")
