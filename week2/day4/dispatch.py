import re

from pydantic import ValidationError

from tools import OrderStatusArgs, get_order_status

TOOLS = {"get_order_status": (OrderStatusArgs, get_order_status)}


def run_tool(name: str, arguments: dict, message: str) -> dict:
    if name not in TOOLS:
        return {"error": f"unknown tool {name}"}
    args_model, function = TOOLS[name]
    try:
        args = args_model.model_validate(arguments)
    except ValidationError as e:
        return {"error": f"invalid arguments: {e}"}
    if not re.search(rf"(?<!\d){args.order_number}(?!\d)", message):
        return {"error": "order number not in customer message. The customer did not give this number: do not mention"
                         " it, ask for their order number."}
    return function(args)
# TOOLS is your allow-list, a map from name to argument class and function.
# name not in TOOLS rejects anything you didn't offer.
""" args_model, function = TOOLS[name] unpacks the pair."""
""" model_validate checks a dict, whereas model_validate_json checks a string."""
# re.search is your grounding check, run before the function and checks whether the order number appears
# in the customer's message.
# Errors are returned, not raised, so they can go back to the model.
# Each test covers one path through the function.
# (?<!\d) and (?!\d) are negative lookbehind/lookahead assertions meaning "not immediately preceded or followed by
# another digit"—so searching for order 4821 won't accidentally match 48213