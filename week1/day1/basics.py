# Declaring variables
name = "James"
age = 20
height = 6.2
is_learning = True
print(age + 1)
# age="Thirty"
print(name, age, height, is_learning)
print(type(name), type(age), type(height), type(is_learning))
# print(age+1) // will give TypeError: unsupported operand type(s) for +: 'int' and 'str'

# Mixing text and numbers
print("Age: " + str(age))
print(f"{name} is {age} years old and {height} feet tall")

# Converting types

print(float("3.6") * 3)
# text_number = "Forty_One"
# print(int(text_number) + 1)

