numbers = {1, 2, 3, 3, 2, 1}
print(numbers)
numbers.add(4)
numbers.discard(10)
# Unlike set.remove(), the discard() method does not raise an exception when an element is missing from the set.

print(len(numbers))  # 4
print(3 in numbers)  # True

numbers2 = {5, 6, 1}

print("Union")
print(numbers | numbers2)  # Union of both sets
print("Common/Intersection")
print(numbers & numbers2) # Intersection meaning common in both
print("Difference")
print(numbers - numbers2) # in numbers but not in numbers2

animals = ["Cat", "Dog", "Pig", "cat", "Dog", "Mouse"]
print(list(set(animals)))  # removes duplicates by converting to set and then to list. Order can differ

#POINT: {} with nothing inside creates an empty dict, not an empty set. For an empty set you write set().
print(set())
# numbers.remove(10)
# print(numbers[0])
# # print(numbers[0])  gives TypeError: 'set' object is not subscriptable.
# -> A set has no order and no fixed positions for elements, so "item number 0" has no meaning

