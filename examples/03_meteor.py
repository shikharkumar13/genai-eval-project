import nltk
from nltk.translate.bleu_score import sentence_bleu
from nltk.translate.meteor_score import meteor_score

nltk.download("wordnet", quiet=True)       # the synonym dictionary METEOR uses

reference = "please help the customer with her new phone".split()
answer = "please assist the customer with her phones".split()

print("BLEU-2:", round(sentence_bleu([reference], answer, weights=(0.5, 0.5)), 2))
print("METEOR:", round(meteor_score([reference], answer), 2))
