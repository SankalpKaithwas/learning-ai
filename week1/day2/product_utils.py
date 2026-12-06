def apply_discount(price, percent):
    return price * (1 - percent / 100)


def format_price(price):
    return f"${price:,.2f}"
# {price:,.2f} formats a number with thousands separators (,) and 2 decimal places (.2f). 1234.5 becomes $1,234.50.

print("product_utils loaded, __name__ is", __name__)

if __name__ == "__main__":
    print(format_price(1234.5))