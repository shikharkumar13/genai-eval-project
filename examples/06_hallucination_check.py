import re

policy = """Items can be returned within 10 days of delivery.
Refunds reach your account in 5 working days. Delivery is free above Rs 499."""

def numbers_not_in_source(answer, source):
    in_answer = set(re.findall(r"\d+", answer))
    in_source = set(re.findall(r"\d+", source))
    return sorted(in_answer - in_source)

good = "You can return it within 10 days. The refund takes 5 working days."
bad = "You can return it within 30 days. The refund takes 5 working days."

print("Good answer:", numbers_not_in_source(good, policy))
print("Bad answer: ", numbers_not_in_source(bad, policy))
