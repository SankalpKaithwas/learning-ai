from pydantic import BaseModel
# from pydantic import BaseModel imports the base class. Your model inherits from it,
# as class Product extends BaseModel would in Java.

class Product(BaseModel):
    name: str
    price: float
    stock: int = 0


p = Product(name="Laptop", price=1000)
print(p)
print(p.price, type(p.price))
# 1000 is an int, but the field is a float. Pydantic converts it, so p.price becomes 1000.0.
# This conversion is called ""coercion"".

q = Product(name="Mouse", price="25.5", stock="10")
print(q)
print(type(q.price), type(q.stock))

print(p.model_dump())
print(p.model_dump_json())
"""
model_dump() converts the model to a plain dict, and 
model_dump_json() converts it to a JSON string.
"""

laptop2 = Product(name="Laptop", price="123", stock=1)

print(laptop2)