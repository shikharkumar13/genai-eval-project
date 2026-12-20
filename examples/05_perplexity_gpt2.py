# pip install torch transformers   (downloads GPT-2, about 500 MB, the first time)
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2").eval()

def perplexity(text):
    ids = tokenizer(text, return_tensors="pt").input_ids
    with torch.no_grad():
        loss = model(ids, labels=ids).loss     # average surprise per token
    return torch.exp(loss).item()

for text in ["The tea is hot and fresh.", "The moon eats tax on Tuesday."]:
    print(f"{perplexity(text):8.1f}  {text}")
