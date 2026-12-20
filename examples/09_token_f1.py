# Token F1: the usual score for short answers in question answering
from collections import Counter

def tokens(text):
    return text.lower().replace(".", "").replace(",", "").replace("?", "").split()

def token_f1(answer, reference):
    common = Counter(tokens(answer)) & Counter(tokens(reference))   # words in both
    same = sum(common.values())
    if same == 0:
        return 0.0, 0.0, 0.0
    precision = same / len(tokens(answer))
    recall = same / len(tokens(reference))
    return precision, recall, 2 * precision * recall / (precision + recall)

reference = "Alexander Fleming"
for answer in ["Alexander Fleming", "Fleming", "Fleming discovered it in 1928"]:
    p, r, f = token_f1(answer, reference)
    print(f"{answer:30} precision={p:.2f}  recall={r:.2f}  F1={f:.2f}")
