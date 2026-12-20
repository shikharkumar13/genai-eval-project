from rouge_score import rouge_scorer

reference = "The kettle works well but the lid broke after two weeks."
answers = {
    "Good summary": "The kettle works well but its lid broke in two weeks.",
    "Missing the problem": "The kettle works well.",
    "Wrong fact": "The kettle works well but the lid broke after two years.",
}

scorer = rouge_scorer.RougeScorer(["rouge1", "rougeL"], use_stemmer=True)
for name, text in answers.items():
    s = scorer.score(reference, text)      # reference first, then the answer
    print(f"{name:20} ROUGE-1 recall={s['rouge1'].recall:.2f}  "
          f"precision={s['rouge1'].precision:.2f}  ROUGE-L F1={s['rougeL'].fmeasure:.2f}")
