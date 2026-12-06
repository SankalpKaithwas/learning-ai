fruits = ["apple", "papaya", "Mango"]

# for loops -> The colon (:) opens the block, and the indented lines under it are the loop body.
# Indentation is part of the syntax here, not just style.
for fruit in fruits:
    print(fruit)

for i in range(3):  # starts at 0 index till 3rd "index" i.e. 2. 3rd is excluded
    print(i)

for index, fruit in enumerate(fruits):
    print(index, fruit)
# enumerate(fruits) gives you the index and the item together

# looping on dicts -
person = {"name": "Blake", "age": 76}
for key, value in person.items():
    print(key, value)
# person.items() gives key-value pairs, and key, value unpacks each pair

for key in person.items():
    print(key)
# person.items() - Each item it produces is a tuple, an ordered pair written in round brackets ('name', 'Blake'), a
# tuple. With only one variable 'key', key receives the whole pair.

for per in person:
    print(per) # just prints keys

# looping using range() -
for number in range(1, 6): # starts at 1st index till 5th "index" i.e. 5. 6th is excluded
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")

count = 0
while count < 4:
    print(count)
    count += 1
