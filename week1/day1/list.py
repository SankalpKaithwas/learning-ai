fruits = ["apple", "banana", "cherry"]
print(fruits)
print(fruits[0])
print(fruits[-1]) # (-) values start from the last
print(len(fruits))

fruits.append("mango")
print(fruits)
fruits.remove("banana")
print(fruits)

print("apple" in fruits) # returns true or false

# i = fruits[10]
# print(i) #IndexError: list index out of range

if "grape" in fruits:
    fruits.remove("grape") # not removed as condition is false. Java's list.contains() equivalent

# print(fruits.remove("remove"))
# Doesn't give true or false like java's list.remove().
# And fails loudly with - ValueError: list.remove(x): x not in list

fruits.append("guava")
fruits.append("Strawberry")
print(fruits)
first_2 = fruits[:2]   # items at index 0–1
last_2  = fruits[-3:]  # items from 3rd-from-end to end

print(f"First 2: {first_2}, last 2: {last_2}")