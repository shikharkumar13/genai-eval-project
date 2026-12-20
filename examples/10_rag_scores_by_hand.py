# The four RAG scores, worked out with labels that a person wrote.
# In a real project, an LLM judge writes these labels (see 11_ragas_scores.py).

# What the retriever returned, best match first. True = useful for the question.
retrieved = [
    ("Opened earphones cannot be returned, unless they are faulty.", True),
    ("Delivery is free for orders above Rs 499.", False),
    ("Items can be returned within 10 days of delivery.", True),
    ("Electronics have a 1 year warranty.", False),
]

# 1. Context precision, simple version: how many retrieved chunks are useful?
useful = sum(ok for _, ok in retrieved)
print(f"Context precision (simple): {useful}/{len(retrieved)} = {useful / len(retrieved):.2f}")

# 1b. Context precision, the RAGAS way: useful chunks near the top count more.
found, scores = 0, []
for rank, (_, ok) in enumerate(retrieved, start=1):
    if ok:
        found += 1
        scores.append(found / rank)          # precision at this rank
print(f"Context precision (ranked): {sum(scores) / len(scores):.2f}")

# 2. Context recall: how many facts of the reference answer are in the chunks?
reference_claims = {
    "Opened earphones can be returned only if they are faulty": True,   # in chunk 1
    "A faulty item must be reported within 48 hours, with a photo": False,  # never retrieved
}
found = sum(reference_claims.values())
print(f"Context recall: {found}/{len(reference_claims)} = {found / len(reference_claims):.2f}")

# 3. Faithfulness: how many claims of the bot's answer are supported by the chunks?
answer_claims = {
    "Opened earphones can be returned only if they are faulty": True,
    "You can exchange them for free within 30 days": False,             # invented
}
ok = sum(answer_claims.values())
print(f"Faithfulness: {ok}/{len(answer_claims)} = {ok / len(answer_claims):.2f}")
