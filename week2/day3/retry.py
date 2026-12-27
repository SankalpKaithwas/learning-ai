from pydantic import ValidationError

from schemas import TicketResult


def extract_with_retry(prompt, ask, schema=TicketResult, max_attempts=3) -> TicketResult:
    current = prompt
    for attempt in range(1, max_attempts + 1):
        raw = ask(current)
        try:
            return schema.model_validate_json(raw)
        except ValidationError as e:
            print(f"attempt {attempt} failed")
            current = f"{prompt}\n\nYour previous reply:\n{raw}\n\nValidation error:\n{e}\n\nReply with corrected JSON only."
    raise RuntimeError(f"no valid reply after {max_attempts} attempts")

# schema=TicketResult is a default value, so extract.py keeps working unchanged.
# schema.model_validate_json uses whichever class you pass, like passing Class<T> in Java.

def make_fake(replies):
    queue = iter(replies)

    def fake_ask(prompt):
        print("--- prompt sent ---")
        print(prompt)
        return next(queue)

    return fake_ask


GOOD = '{"category": "billing", "priority": "high", "summary": "Charged twice."}'
BAD = '{"category": "billing", "priority": "urgent", "summary": "Charged twice."}'

if __name__ == "__main__":
    print(extract_with_retry("Classify: I was charged twice.", make_fake([GOOD])))

# ask is a function passed as a parameter, like injecting a Function<String, String>.
# current is what gets sent, while prompt stays unchanged.
# range(1, max_attempts + 1) counts 1, 2, 3 because the end is excluded.
# return inside try leaves the loop as soon as a reply is valid.
# The new current holds the original prompt, the bad reply and the error. Each call has no memory, so all three must be sent.
# raise RuntimeError reports a clear failure after the last attempt.
# iter and next hand out the fake replies one at a time.
# fake_ask is defined inside make_fake, so it can still use queue (a closure).