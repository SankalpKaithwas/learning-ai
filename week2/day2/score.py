from llm import  ask_local
from prompts import PROMPTS
from tickets import TICKETS, EXPECTED, HOLDOUT_TICKETS, HOLDOUT_EXPECTED, FRESH_TICKETS, FRESH_EXPECTED

VARIANT = "v6"
MODEL = "gemma3:4b"

def parse_answer(answer: str) -> dict:
    result = {}
    for line in answer.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip().lower()] = value.strip().lower()
    return result

# parse_answer turns the model's text into a dict, so code can read the fields.
# answer.splitlines() breaks the text into lines.
# line.split(":", 1) splits at the first colon only, so a summary containing a colon stays in one piece.
# .strip().lower() removes spaces and capitals, so Billing and billing match.

correct_category = 0
correct_priority = 0

DATASET = "fresh"  # "original", "holdout" or "fresh"

SETS = {
    "original": (TICKETS, EXPECTED),
    "holdout": (HOLDOUT_TICKETS, HOLDOUT_EXPECTED),
    "fresh": (FRESH_TICKETS, FRESH_EXPECTED),
}
print("Model:", MODEL, "| Variant:", VARIANT, "| Dataset:", DATASET)
tickets, expected_answers = SETS[DATASET]

for ticket, expected in zip(tickets, expected_answers):
    answer = ask_local(PROMPTS[VARIANT].format(ticket=ticket), model=MODEL)
    parsed = parse_answer(answer)
    category_ok = parsed.get("category") == expected["category"]
    priority_ok = parsed.get("priority") == expected["priority"]
    correct_category += category_ok
    correct_priority += priority_ok
    print(ticket[:40], "| category:", category_ok, "| priority:", priority_ok)
    if not (category_ok and priority_ok):
        print("   expected:", expected)
        print("   got:     ", parsed)

print(f"correct category: {correct_category}, correct priority: {correct_priority}, out of {len(tickets)}")

"""
# zip(TICKETS, EXPECTED) walks both lists together, ticket by ticket. Java has no direct equivalent, so you'd loop by index.
# parsed.get("category") returns None instead of failing if the model didn't produce that line.
# correct_category += category_ok adds True as 1 and False as 0. In Python bool counts as an integer, which
# Java doesn't allow.
# ticket[:40] is a slice that prints just the start of the ticket upto 39 index.

# tickets, expected_answers = SETS[DATASET] unpacks the tuple into two variables. A misspelled name raises KeyError
 instead of silently running the wrong set.
"""

