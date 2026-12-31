from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

ORDER_STATUS = {
    "name": "get_order_status",
    "description": "Gets the current status of a customer's order.",
    "parameters": {
        "type": "object",
        "properties": {"order_number": {"type": "string", "description": "Digits only"}},
        "required": ["order_number"],
    },
}

config = types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=[ORDER_STATUS])]
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Where is order 48213?",
    config=config,
)

if response.function_calls:
    call = response.function_calls[0]
    print("tool:", call.name, "| args:", call.args)
else:
    print("text:", response.text)

# ORDER_STATUS describes the tool. The model sees only this, not your code.
# description helps it decide when to use the tool.
# parameters describes the arguments, and required makes the number mandatory.
# config offers the tool with the request.
# response.function_calls holds any requested calls. The model decides when to call a function and what parameters
# to pass.
# Otherwise you get normal text.(else block)