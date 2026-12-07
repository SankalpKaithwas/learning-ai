from shop.models import Product

laptop = Product("Laptop", 1000)
print(laptop.sale_price(12))


# from shop.models import Product, imports the class through the same dotted path(as explained in models.py).

# _init__.py runs once per program run, the first time anything from the package is imported.
# Python remembers modules it has already loaded, so a second from shop... import in the same run doesn't print again.
# It runs before the package's modules load, so the order was: shop/__init__.py, then models.py,
# then pricing.py, then your own code.