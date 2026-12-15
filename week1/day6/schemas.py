from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator


class ProductCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=1, max_length=255)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)


class ProductOut(ProductCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

# ProductCreate is your request DTO and ProductOut your response DTO. Product stays the entity.
# "str_strip_whitespace" trims names before validating, so "   " is rejected
# "from_attributes=True" lets Pydantic read fields from a Product object.
# ConfigDict holds the settings for a Pydantic model, such as "trim strings". The attribute
# must be named model_config. It's like putting a Jackson annotation on a whole class.

class ProductUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str | None = Field(default=None, min_length=1, max_length=255)
    price: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)

    @field_validator("name", "price", mode="before")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("must not be null")
        return value

# The reject_null field_validator - Missing fields are skipped, but an explicit null is rejected.
