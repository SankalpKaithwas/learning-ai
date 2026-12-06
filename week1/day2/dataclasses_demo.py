from dataclasses import dataclass

@dataclass()
class Product:
    name: str
    price: float
    stock: int = 0

    def discounted_price(self, percent: float) -> float:
        return self.price * (1 - percent / 100)


laptop = Product("Laptop", 1000)
print(laptop)
print(laptop.stock)

other = Product("Laptop", 1000)
print(laptop == other) # True - the dataclass compares field values.
# For the dataclass - laptop == other prints True.
# The generated __eq__ compares field values (name, price, stock), not memory locations.
# Python's plain-class == behaves like Java's == on objects, comparing identity. A dataclass behaves like a record's equals().

mouse = Product(name="Mouse", price=25.5, stock=10)
print(mouse)

# @dataclass sits above the class and is called a decorator.
# It writes boilerplate for you: __init__, a readable __str__/__repr__, and __eq__.
# Java comparisons: a record.
# name: str declares a field with a type hint. Unlike the __init__ version from last step, you no longer
# write self.name = name by hand. The dataclass reads these annotations and generates the constructor.
# stock: int = 0 gives a default value, so Product("Laptop", 1000) works without a stock argument.
# Same idea as the default argument you used in greet.
# percent: float and -> float are type hints on a method: the parameter type and the return type.
# They are Java's double percent and double return type, but placed after the name.

free = Product("Headphone", "free")
print(free) # compiles and gives output with price = 'free'
# Important: type hints are not enforced when the program runs. Python reads them as documentation, and
# tools like PyCharm and mypy use them to warn you, but Python itself won't stop Product("Laptop", "free").
# Enforcement comes with Pydantic on Day 3, which is why it's so popular for validating LLM output.

