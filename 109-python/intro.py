print("Hello world from Python") # string
print(72) # Integer (INT)
print(9.99) # float
print(True) # boolean (bool)

# comment goes here
"""
docstring
this is 
a 
multiline comment
"""

# Variables
name = "John"
last_name = "Huynh"
age = 40
attended_class = True
PI = 3.1416 # upper cases is identified by CAPS
PI_NUMBER = 8675309

print(name)
print(PI)

# Concantenation (placing things together)
print("My name is " + name + " " + last_name )
print("I am " + str(age) + " years old.")

# f-string cleaner concantenation
print(f"Hello, my name is {name}. I am {age} years old.")

# data types with Type()
print(type(name)) # <class 'str'>
print(type(72)) # <class 'int'>
print(type(24.99)) # <class 'float'>
print(type(False)) # <class 'bool'>


print("\nhere a new line")


# input()
value1 = int(input("Enter the first value: ")) # int(input()) to fix integer problem
value2 = int(input("Enter the second value: "))


print(f"Addition value1 + value2 = {value1 + value2}") # addition
print(int(value1) + int(value2))

print(f"Subtraction value1 - value = {value1 - value2}") # subtraction


