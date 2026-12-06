from pathlib import Path

def greet(name, greeting="Hello"):
    return F"{greeting}, {name}!"


# def greet(name, greeting="Hello"): defines a function. def is the keyword, and there's no return type or access modifier -
# - like Java's public String greet(...). The colon and the indented body work like the loops.
# greeting="Hello" is a default value. If the caller leaves it out, "Hello" is used.
# Java has no direct equivalent, since you'd write an overloaded method.
# return f"..." sends a value back, as in Java. A function with no return gives back None.
# greet("James") uses the default. greet("James", "Welcome") overrides it.
# greet(greeting="Hi", name="Blake") uses keyword arguments: you name the parameters, so the order doesn't matter.
# You'll see this style constantly in LLM API calls, such as client.generate(model=..., temperature=...).

print(greet("James"))
print(greet("Jim", "Welcome"))
print(greet(greeting="Hi There", name="Max"))


# Exercise=>
# Biggest number is list -
print("#1. Biggest number is list -")
def find_biggest(list_numbers):
    biggest = list_numbers[0]
    for number in list_numbers:
        if number > biggest:
            biggest = number
    return biggest

numbers = [-5, -1, -8]
print(find_biggest(numbers))

# combining dicts
print("#2. combining dicts - ")
a = {"x": 1, "y": 2}
b = {"y": 99, "z": 3}

def merge_dicts(a, b):
    merged = {**a, **b}
    # Precedence: If both dictionaries share the same keys, the values from b (the second dictionary) will overwrite the values from a.
    print(merged)
merge_dicts(a,b)

# removing duplicates from list
def unique(number_list):
    unique_list = []
    for number in number_list:
        if number not in unique_list:
            unique_list.append(number)
    return unique_list

numbers_list = [3, 1, 3, 2, 1]
print(unique(numbers_list))


# fizzbuzz
print("#4. FizzBuzz -")
def fizzbuzz(limit):
    if limit > 0:
        for i in range(1, limit+1):
            if i % 3 == 0 and i % 5 == 0:
                print(f"{i} - FizzBuzz")
            elif i % 3 == 0:
                print(f"{i} - Fizz")
            elif i % 5 == 0:
                print(f"{i} - Buzz")
            else:
                print(i)

fizzbuzz(16)

# longest line is sample file
print("#5. longest line is sample file - ")
def longest_line(path):
    with open(path, "r", encoding="utf-8") as file:
        longest=""
        for line in file:
            line=line.strip()
            if len(line) > len(longest):
                longest = line
    return longest
print(longest_line(Path(__file__).parent / "sample.txt"))