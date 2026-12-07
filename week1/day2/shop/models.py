from dataclasses import dataclass
from shop.pricing import apply_discount


@dataclass
class Product:
    name: str
    price: float

    def sale_price(self, percent):
        return apply_discount(self.price, percent)





# __init__.py marks the folder as a package, and it runs when the package is first imported.
# It can be empty. Think of it as the package's own startup file.
# from shop.pricing import apply_discount uses dots to walk down the path: package shop, module pricing, then the function.
# Product.sale_price calls a function from a different module(use_package.py), which is how real projects are organized.