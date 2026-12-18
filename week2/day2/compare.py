import time

from llm import ask_local
from prompts import PROMPTS
from tickets import TICKETS

VARIANT = "v2"
for ticket in TICKETS:
    prompt = PROMPTS[VARIANT].format(ticket=ticket)
    start = time.perf_counter()
    answer = ask_local(prompt)
    elapsed = time.perf_counter() - start
    print("TICKET:", ticket)
    print(answer)
    print("seconds:", round(elapsed, 2))
    print("-" * 40)

# from llm import ask_local works because the scripts share a folder, which is where Python looks for imports.
# PROMPTS["v1"].format(ticket=ticket) fills the placeholder, like String.format in Java.
# "-" * 40 repeats the dash 40 times for a separator line.
# The script sends one request per ticket, so five calls in total.
# VARIANT = "v2" selects which prompt to run, so one script tests all versions.
