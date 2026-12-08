import json
from pydantic import Field, BaseModel


class Category(BaseModel):
    id: int
    name: str

# class Category(BaseModel) is a second, smaller model. It must be defined above Product, since Product uses it.


class Product(BaseModel):
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    tags: list[str] = []
    category: Category
# tags: list[str] = [] is a list of strings with an empty default. In plain Python, a mutable default like
# this is a trap, but Pydantic gives each object its own copy.
# category: Category uses the other model as a type. Pydantic validates the nested part with Category's own rules.

raw = """
{
"color":"red",
  "name": "Laptop",
  "price": 999.99,
  "tags": ["tech", "work"],
  "category": {"id": "1", "name": "Electronics"}
}
"""
# raw is a JSON string. The triple quotes (""") let a string span several lines.

product = Product.model_validate_json(raw)
print(product)
print(product.category.name)
print(type(product.category))
# Product.model_validate_json(raw) parses the JSON text and validates it in one call, then
# builds the whole structure: a Product containing a Category object, not a dict.
# That's why product.category.name works with a dot instead of ["name"]


data = json.loads(raw)
print(type(data))
same = Product.model_validate(data)
print(type(same))
print(product == same)

print(product.model_dump())
# product.model_dump() turns everything, including the nested object, back into plain dicts and lists.