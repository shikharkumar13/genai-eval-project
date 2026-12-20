# GenAI evaluation project

Compare language models on four real tasks of an online store: support answers,
review summaries, reading order emails, and safety tests.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run without any API key

```bash
python report.py runs/sample
python agreement.py runs/sample
```

The answers, judgements, human labels, times and prices of `model_a`, `model_b`
and `model_c` were written by hand for teaching. They are not results of real models.

## Run with real models

1. Copy `.env.example` to `.env` and add your keys.
2. In `config.py`, keep only the models you have keys for, and update the prices.
3. Run:

```bash
python generate.py       # save the answers
python make_labels.py    # make the sheet, then fill the "human" column yourself
python judge.py          # a strong model checks the same answers
python report.py         # scorecard, failures and decision
python agreement.py      # compare the judge with you
```

The `examples/` folder has the small scripts from the article. Run them from this folder,
for example `python examples/01_bleu.py`.
`05_perplexity_gpt2.py` also needs `pip install torch transformers`.
