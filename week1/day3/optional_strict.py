from pydantic import BaseModel, ConfigDict, ValidationError


class Product(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    price: float
    discount: float | None = None
# model_config = ConfigDict(extra="forbid") sets the model's behavior.
# forbid rejects unknown keys.
# The other values are "ignore" (the default) and "allow" (keep them as extra attributes).
# discount: float | None = None means "a float, or None", read the | as "or".
# It's like a nullable Double in Java. The = None makes the field optional to supply.

a = Product(name="Laptop", price=999.99)
print(a)
print(a.discount)

b = Product(name="Laptop", price=999.99, discount=None)
print(b.discount)
print(a == b)
# Product(name="Laptop", price=999.99) leaves discount out, so it becomes None.
# discount=None passed explicitly gives the same result, which is why a == b can be True.
# when a field is left out, it still exists on the object and holds its default.

try:
    Product(name="Laptop", price=999.99, colour="red")
except ValidationError as error:
    print(error)
