
def to_price(text):
    try:
        return float(text)
    except ValueError:
        print(f"Invalid price: {text}")
        return None
    finally:
        print("Finished Checking: ", text)

print(to_price("19.23"))
print(to_price("Free"))

def set_discount(percent):
    if percent < 0 or percent > 100:
        raise ValueError(f"percent must be between 0 and 100, got {percent}")
    return percent

class OutOfStockError(Exception):
    pass

def buy(stock):
    if stock == 0:
        raise OutOfStockError("no items left")
    return stock - 1

try:
    set_discount(150)
except ValueError as error:
    print("Caught:", error)

try:
    buy(0)
except OutOfStockError as error:
    print("Caught:", error)


# Order of finally and return. Python computes the return value first, then runs finally, then hands
# the value back to the caller. So finished checking ... prints before the caller's print(...) shows
# the result. So except runs before finally.
# finally runs even when the exception isn't caught.




