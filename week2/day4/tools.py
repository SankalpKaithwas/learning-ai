from pydantic import BaseModel, Field

ORDERS = {"48213": "shipped", "48214": "processing"}


class OrderStatusArgs(BaseModel):
    order_number: str = Field(pattern=r"^\d+$")


def get_order_status(args: OrderStatusArgs) -> dict:
    status = ORDERS.get(args.order_number)
    if status is None:
        return {"found": False, "error": f"No order {args.order_number} found"}
    return {"found": True, "status": status}

# ORDERS is a fake database, like a Map<String, String>.
# OrderStatusArgs is the input DTO, and pattern allows digits only.
# get_order_status accepts only an already validated object.
# ORDERS.get(...) returns None for a missing key instead of raising.
# Both outcomes return a dict, which can be sent back to the model as JSON
