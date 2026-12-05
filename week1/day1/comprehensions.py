numbers = [1, 2, 3, 4, 5, 6, 7]
squares = []

for n in numbers:
    squares.append(n * n)
print(squares)

squares2 = [n * n for n in numbers]  # Read it as "give me n * n for each n in numbers"
print(squares2)

even = [n for n in numbers if n % 2 == 0]
print(even)

names = ["tom", "jerry", 'Tweety']
upperNames = [name.upper() for name in names]
print(upperNames)

lowerNames = [name.lower() for name in names]
print(lowerNames)

lengths = {name: len(name) for name in names}
print(lengths)
# {name: len(name) for name in names} is a dict comprehension, using curly braces
# and key: value. It builds {"tom": 3, "jerry": 5, "Tweety": 6} a new dict. Meaning - For every
# name in names write its name: length


# Write a comprehension that gives only the numbers greater than 3, with each one doubled.
doubled = [number * 2 for number in numbers if number > 3]
print(doubled)
