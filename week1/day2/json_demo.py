import json
from pathlib import Path

product = {
    "name": "Laptop",
    "price": 1000.5,
    "tags": ["tech", "work"],
    "in_stock": True,
    "discount": None,
    "sizes": sorted({4, 2, 3}),
    "pets":list({"Cat", "Mouse", "Dog"})
}

text = json.dumps(product, indent=2)
print(text)
print(type(text))

try:
    back = json.loads(text)
    print(back["tags"][0])
    print(type(back))
except json.JSONDecodeError as error:
    print("Bad JSON:", error)

# Reading and writing json to .json file
path = Path(__file__).parent / "product.json"

with open(path, "w", encoding="utf-8") as file:
    json.dump(product, file, indent=2)

with open(path, "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(f"Read from a file - {loaded}")

print(loaded == product)

"""
# json.dumps(product, indent=2) converts a Python object to a JSON string. 
 indent=2 makes it pretty-printed. It's Jackson's writeValueAsString.
 
# json.loads(text) parses a JSON string into Python objects, like readValue. You get a normal dict 
 back, so back["tags"][0] works like anything else you've done.

# Type translation: Python True, False, None become JSON true, false, null. Look at your printed output to see it.

# json.dump(product, file, indent=2) writes JSON directly to a file (no s), and json.load(file) reads
 it back. The "w" mode opens the file for writing, and it creates the file or 'replaces' its contents.

# loaded == product compares two dicts by their contents, like the dataclass == you tested earlier. 
"""











