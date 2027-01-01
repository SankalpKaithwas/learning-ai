import httpx
from dispatch import run_tool

ORDER_STATUS = {
    "type": "function",
    "function": {
        "name": "get_order_status",
        "description": "Gets the current status of a customer's order.",
        "parameters": {
            "type": "object",
            "properties": {"order_number": {"type": "string", "description": "Digits only"}},
            "required": ["order_number"],
        },
    },
}

MESSAGE = "Where is order 48213?"

response = httpx.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "qwen3.5:2b",
        "messages": [{"role": "user", "content": MESSAGE}],
        "tools": [ORDER_STATUS],
        "stream": False,
        "think": False,
    },
    timeout=120,
)
response.raise_for_status()
reply = response.json()["message"]
print("raw reply:", reply)
if reply.get("tool_calls"):
    for call in reply["tool_calls"]:
        name = call["function"]["name"]
        arguments = call["function"]["arguments"]
        print("tool:", name, "| args:", arguments)
        result = run_tool(name, arguments, MESSAGE)
        print("result:", result)
else:
    print("text:", reply["content"])

# ORDER_STATUS is the same description as before(choose_tool.py), wrapped in the type/function shape Ollama expects.
# /api/chat takes a list of messages, unlike /api/generate, which takes one prompt.
# "role": "user" marks this as the customer's message.
# "tools" is the list you offer.
# "think": False turns off the reasoning step to keep replies quicker.
# reply is the model's message object.
# reply.get("tool_calls") is None if the model answered in text.
# The for loop handles more than one requested call.
# arguments arrives as a dict, ready for your dispatcher.

# Only the ORDER_STATUS description goes to the model.
# Workflow -
# ORDER_STATUS (description) → model
# model → "please call get_order_status with 48213"   ← just data
# your code → prints it, and stops there

# The import brings in your dispatcher, which imports tools.py.
# name and arguments are what the model asked for.
# run_tool checks the allow-list, arguments and grounding, then calls the function.
# MESSAGE is passed for the grounding check.
# result is what your code produced. The model hasn't seen it yet.