from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class TicketResult(BaseModel):
    category: Literal["billing", "technical", "account", "feature_request", "unclear"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(min_length=1, max_length=200)
#"unclear" gives the model a valid way to say it can't classify, instead of forcing a guess.

class TicketFields(BaseModel):
    order_number: str | None = Field(pattern=r"^\d+$")
    refund_requested: bool

# str | None means a string or nothing. JSON null becomes Python None.
# pattern=r"^\d+$" allows digits only, so #48213 or unknown is rejected.
# r"..." is a raw string, so \d needs no double backslash as it would in Java.
# There's no default, so the key must be present, even if its value is null.
# refund_requested: bool is a yes/no field.

if __name__ == "__main__":
    raw = '{"category": "billing", "priority": "high", "summary": "Charged twice."}'
    try:
        result = TicketResult.model_validate_json(raw)
        print(result)
        print(result.priority)
    except ValidationError as e:
        print(e)

# from typing import Literal lets you restrict a field to exact values.
# The pydantic import brings in the base class, field rules and the validation exception.
# class TicketResult(BaseModel) defines DTO, and inheriting from BaseModel adds validation.
# category and priority use Literal, which acts much like a Java enum during validation.
# summary must be 1 to 200 characters. This isn't the same as your 20-word rule.
# if __name__ == "__main__": runs the block only when you execute this file, like main.
# raw is a string pretending to be the model's reply.
# model_validate_json parses and validates in one call, like Jackson plus @Valid.
# print(result.priority) shows that you get a typed object, so no dictionary lookup is needed.
# except ValidationError is your catch block. The error text is what we'll later send back on retry.