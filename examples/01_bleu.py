from nltk.translate.bleu_score import sentence_bleu

reference = "you can return the kettle within 10 days".split()
answers = {
    "Same words, small change": "you can return the kettle in 10 days",
    "Same meaning, other words": "returns are accepted for 10 days after delivery",
    "Opposite meaning": "you cannot return the kettle within 10 days",
}

for name, text in answers.items():
    score = sentence_bleu([reference], text.split(), weights=(0.5, 0.5))
    print(f"{name:27} BLEU-2 = {score:.2f}")
