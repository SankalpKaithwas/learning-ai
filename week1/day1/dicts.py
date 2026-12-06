person = {"name": "Emma", "age": 30, "skills": ["Java, Spring Boot, Cucumber BDD"]}

print(person["name"])
print(person["age"])
print(person.get("skills"))

person["age"] = 29
person["city"] = "New York"
print(person)

print("name" in person)  # returns True as name key is present in person dict

print(len(person))  # prints the number of keys in dict i.e. counts the pairs
print(person.keys())
print(person.values())

print(person.get("email"))  # returns the value if present otherwise None(default). None is Pythons null
# print(person["email"])  # returns KeyError: 'email'
print(person.get("email", "Not Provided"))  # returns the value if present otherwise the "Not Provided"

# to create an empty dict -
my_dict = {}

numbers = {"one": 1, "three": 3, "five": 5, "Seven": 7, "nine": 9}
one = numbers.get("two", 2)
print(one)

# # looping
# for number in numbers:
#     print({f"{number}:{numbers[number]}"})
# # OR -
# for number in numbers:
#     print({f"{number}:{numbers.get(number)}"})
# BEST -
for key, value in numbers.items():
    print(f"{key}:{value}")