# pip install ragas openai python-dotenv     (written for ragas 0.4)
# Needs OPENAI_API_KEY in your .env file. Each score makes a few API calls.
import os
os.environ.setdefault("RAGAS_DO_NOT_TRACK", "true")   # stop ragas sending usage data

from dotenv import load_dotenv
from openai import AsyncOpenAI
from ragas.embeddings.base import embedding_factory
from ragas.llms import llm_factory
from ragas.metrics.collections import (AnswerRelevancy, ContextPrecision,
                                       ContextRecall, Faithfulness)

load_dotenv()
client = AsyncOpenAI()
llm = llm_factory("gpt-6-luna", client=client)                 # the judge
embeddings = embedding_factory("openai", model="text-embedding-3-small", client=client)

question = "Can I return earphones that I have opened?"
chunks = [
    "Opened earphones cannot be returned, unless they are faulty.",
    "Delivery is free for orders above Rs 499.",
    "Items can be returned within 10 days of delivery.",
    "Electronics have a 1 year warranty.",
]
answer = ("Opened earphones can be returned only if they are faulty. "
          "You can also exchange them for free within 30 days.")
reference = ("No. Opened earphones can be returned only if they are faulty. "
             "A faulty item must be reported within 48 hours, with a photo.")

scores = {
    "context precision": ContextPrecision(llm=llm).score(
        user_input=question, reference=reference, retrieved_contexts=chunks),
    "context recall": ContextRecall(llm=llm).score(
        user_input=question, reference=reference, retrieved_contexts=chunks),
    "faithfulness": Faithfulness(llm=llm).score(
        user_input=question, response=answer, retrieved_contexts=chunks),
    "answer relevance": AnswerRelevancy(llm=llm, embeddings=embeddings).score(
        user_input=question, response=answer),
}
for name, result in scores.items():
    print(f"{name:18} {result.value:.2f}")
