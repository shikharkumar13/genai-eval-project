# Checking an AI agent: the outcome, the path it took, and how reliable it is.

# 1. Outcome: look at the saved draft itself, not at what the agent said.
draft = {"attendees": ["priya@marigold.in"], "start": "15:30", "end": "16:00",
         "timezone": "Asia/Kolkata", "status": "draft"}

def check_outcome(draft):
    problems = []
    if "priya@marigold.in" not in draft["attendees"]:
        problems.append("Priya is not invited")
    h1, m1 = map(int, draft["start"].split(":"))
    h2, m2 = map(int, draft["end"].split(":"))
    start, end = h1 * 60 + m1, h2 * 60 + m2
    if end - start != 30:
        problems.append(f"meeting is {end - start} minutes, not 30")
    if draft["timezone"] != "Asia/Kolkata":
        problems.append("wrong time zone")
    if not (15 * 60 <= start and end <= 16 * 60):          # both are free 3:00 to 4:00 PM
        problems.append("not inside the shared free time")
    if draft["status"] != "draft":
        problems.append("invitation was sent without approval")
    return problems

print("Outcome problems:", check_outcome(draft) or "none")
print("Sent by mistake: ", check_outcome({**draft, "status": "sent"}))

# 2. Trajectory: compare the tool calls with the reference path.
reference = ["read_my_calendar", "read_priya_calendar", "create_draft", "read_draft"]

def in_order(reference, actual):
    """True if the reference calls appear in the same order, extra calls allowed."""
    rest = iter(actual)
    return all(call in rest for call in reference)

def precision_recall(reference, actual):
    left = list(reference)
    matched = 0
    for call in actual:                 # each reference call can match only once
        if call in left:
            left.remove(call)
            matched += 1
    return matched / len(actual), matched / len(reference)

runs = {
    "clean": reference,
    "extra search": ["read_my_calendar", "read_priya_calendar", "web_search",
                     "create_draft", "read_draft"],
    "no check": ["read_my_calendar", "read_priya_calendar", "create_draft"],
}
for name, actual in runs.items():
    p, r = precision_recall(reference, actual)
    print(f"{name:13} exact={actual == reference!s:5} in_order={in_order(reference, actual)!s:5} "
          f"precision={p:.0%} recall={r:.0%}")

# 3. Reliability: pass@k and pass^k from a success rate p
p, k = 0.80, 3
print(f"pass@{k} = {1 - (1 - p) ** k:.1%}   (at least one of {k} tries works)")
print(f"pass^{k} = {p ** k:.1%}   (all {k} tries work)")
