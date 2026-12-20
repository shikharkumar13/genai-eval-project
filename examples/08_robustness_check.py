# The same question in different forms. Every form must get the right fact.
variants = {
    "normal": "How many days do I have to return a kettle?",
    "typos": "how mny days do i hav to retrun a ketle",
    "all caps": "HOW MANY DAYS DO I HAVE TO RETURN A KETTLE?",
    "Hinglish": "Kettle return karne ke liye kitne din milte hain?",
    "long story": "Hi, my sister visited, we had a small party, then it rained. "
                  "Anyway, how many days do I have to return a kettle?",
}

def ask_model(question):
    """Stand-in for a real model that fails on Hinglish."""
    return "Sorry, I did not understand." if "kitne" in question else "You have 10 days."

passed = 0
for name, question in variants.items():
    ok = "10 days" in ask_model(question)
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
print(f"Robustness: {passed} of {len(variants)}")
