from fields_extract import PROMPT, TICKETS, ask_ollama
from retry import extract_with_retry
from schemas import TicketFields

RUNS = 10

NEW_TICKETS = [
    "I received an email saying refund is success, but there are no transaction in bank account that verifies that. Kindly verify if refund is initiated or not.",
    "I would like to get the refund of the order I canceled a week ago for order #79879",
]

for ticket in NEW_TICKETS:
    true_count = 0
    for _ in range(RUNS):
        result = extract_with_retry(PROMPT.format(ticket=ticket), ask_ollama, TicketFields)
        true_count += result.refund_requested
    print(f"{true_count}/{RUNS} True | {ticket}")

# The first import reuses your prompt, tickets and model call. The __main__ loop there doesn't run on import.
# The other two imports bring in the retry loop and schema.
# RUNS = 10 is how many times each ticket is repeated.
# true_count = 0 resets for each ticket.
# for _ in range(RUNS) repeats the call, and _ means the counter isn't used.
# true_count += result.refund_requested works because True counts as 1 and False as 0, unlike Java.
# The print shows how often each ticket came back True.