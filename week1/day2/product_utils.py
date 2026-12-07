def apply_discount(price, percent):
    return price * (1 - percent / 100)


def format_price(price):
    return f"${price:,.2f}"
# {price:,.2f} formats a number with thousands separators (,) and 2 decimal places (.2f). 1234.5 becomes $1,234.50.

print("product_utils loaded, __name__ is", __name__)
# In above ->  _name__ is a variable, and its value comes from Python. You can't change it by editing the code.
# So even if the "if condition" below is commented the print will execute and prints __main__ for __name__

if __name__ == "__main__":
    print(format_price(1234.5))


"""
# __name__ is a special variable. When you run a file directly, Python sets
 it to "__main__". When another file imports it, __name__ is the module's name ("product_utils"). Refer use_module.py
"""