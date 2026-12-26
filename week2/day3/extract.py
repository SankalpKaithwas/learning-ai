import httpx
from pydantic import ValidationError

from schemas import TicketResult


def ask_structured(ticket: str, model: str = "gemma3:4b") -> str:
    prompt = f"""Classify this support ticket and summarize it in one sentence.
Reply as JSON.

<ticket>{ticket}</ticket>"""
    response = httpx.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "format": TicketResult.model_json_schema(),
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["response"]


if __name__ == "__main__":
    raw = ask_structured("It would be great if you added dark mode.")
    print("Raw: ", raw)
    try:
        print(TicketResult.model_validate_json(raw))
    except ValidationError as e:
        print(e)




# The imports bring in the HTTP client, the validation exception and your model.
# ask_structured takes a ticket and returns the raw text, so validation stays separate.
# f"""...""" is a multi-line string that inserts ticket.
# json={...} is the request body, and "stream": False returns one complete reply.
# "format": TicketResult.model_json_schema() is the key line. It turns your class into a JSON schema that constrains the output.
# With format, you got your exact field names, allowed values and plain JSON.
# timeout=120 allows for the model loading.
# raise_for_status() throws on HTTP errors.
# The __main__ block prints the raw reply first, then validates it.
#
# The category definitions are left out for now, so this step tests shape, not accuracy.
# **`stream: False`:**  This is a critical change.  By setting `stream: False`, the `httpx` library tells the
# server to send the *entire* response at once, rather than having it split into chunks. This is generally more
# efficient for large responses and prevents issues with response fragmentation.