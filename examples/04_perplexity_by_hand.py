import math

def perplexity(probabilities):
    logs = [math.log(p) for p in probabilities]
    return math.exp(-sum(logs) / len(logs))

# The chance the model gave to each next word that really came
normal = [0.50, 0.60, 0.40, 0.70]      # "The tea is hot"
strange = [0.50, 0.02, 0.10, 0.01]     # "The moon eats tax"

print("Normal sentence: ", round(perplexity(normal), 1))
print("Strange sentence:", round(perplexity(strange), 1))
