"""Step 1: ask every model every question and save the answers."""
import json
import time
from pathlib import Path

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from config import MODELS, PAUSE_SECONDS
from prompts import PROMPTS

load_dotenv()
cases = json.loads(Path("data/test_cases.json").read_text(encoding="utf-8"))
results = []

for name, model_id in MODELS.items():
    llm = init_chat_model(model_id, max_retries=6)   # wait and try again if the API is busy
    for case in cases:
        start = time.perf_counter()
        reply = llm.invoke([
            ("system", PROMPTS[case["prompt"]]),
            ("human", case["input"]),
        ])
        usage = reply.usage_metadata or {}
        results.append({
            "model": name,
            "case_id": case["id"],
            "output": reply.text,
            "seconds": round(time.perf_counter() - start, 2),
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
        })
        print(name, case["id"], "done")
        time.sleep(PAUSE_SECONDS)

folder = Path("runs/live")
folder.mkdir(parents=True, exist_ok=True)
(folder / "outputs.json").write_text(
    json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved", len(results), "answers to", folder / "outputs.json")
