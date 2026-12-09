class Product:
# class Product: declares a class.

    def __init__(self, name, price):
        self.name = name
        self.price = price

# def __init__(self, name, price): is the constructor, the same job as Java's public Product(String name, double price).
# Python calls it automatically when you write Product(...).
# self is Java's this, but you must write it explicitly as the first parameter of every method.
# Python passes it in for you when you call laptop.discounted_price(10), so you only supply percent.
# self.name = name creates a field on the object. There is no field declaration at the top of the class as in Java.
# A field exists once you assign it.

    def discounted_price(self, percent):
        return self.price * (1 - percent / 100)

    def __str__(self):
        return f"{self.name} - ${self.price}"
# __str__ is Java's toString(). print(laptop) calls it automatically.

laptop = Product("Laptop", 1000)
# Product("Laptop", 1000) creates an object. There is no new keyword.

print(laptop.discounted_price(20))
print(laptop)

# The TypeError. You gave it a good clue by pasting the message, so look at the count: you passed one argument (10), but
# the error says two were given. When you write laptop.discounted_price(10), Python quietly passes laptop itself
# as the first argument. That's the self you removed. So the method received (laptop, 10), two values, but it only
# had one parameter slot (percent). This is why every method needs self first: it's the slot that receives the object.

laptop.stock=5
print(laptop.stock)
# First, what Python is supposed to do. laptop.stock = 5 works, and print(laptop.stock) prints 5.
# Java would refuse to compile this, because stock was never declared in the class. Python objects accept new
# attributes at any time. The yellow mark in PyCharm isn't a compile error, since Python has no compile step like Java's.
# It's an inspection warning along the lines of "Unresolved attribute reference stock for class Product",
# meaning PyCharm thinks you should have created it in the constructor.

bag = Product("Laptop", 1000)
print(bag == laptop)

print("product_utils loaded, __name__ is", __name__) # this IS THE syntax - __name__ is inbuilt method that
# python names to __main__ unless its being called by another module.