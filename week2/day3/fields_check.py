from pydantic import ValidationError

from schemas import TicketFields

raw = '{"order_number": null, "refund_requested": "yes"}'

try:
    print(TicketFields.model_validate_json(raw))
except ValidationError as e:
    print(e)