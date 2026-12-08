from pydantic import BaseModel, Field, ValidationError


class Product(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)


try:
    Product(name="1L", price=12, stock=0)
except ValidationError as error:
    print(error.error_count(), "errors")
    for item in error.errors():
        print(item["loc"], item["msg"], item["type"])

good = Product(name="Laptop", price=897.89)
print(good)

"""
# Field(min_length=2, max_length=50) limits the length of the string, like @Size(min = 2, max = 50).

# Field(gt=0) means greater than 0, so 0 itself is rejected. Java comparison: @Positive.

# Field(default=0, ge=0) gives a default of 0, and ge means greater than or equal to 0, like @Min(0). 
  When a field has constraints, the default goes inside Field as default=0.
  
# except ValidationError as error: catches Pydantic's exception using try/except.

# error.error_count() returns how many problems there were.

# error.errors() returns a list of dicts, one per problem. 
  Each has loc (the field name, as a tuple), msg (a readable message), and type (an error code).
"""