# using range
for number in range(1, 6):
    print(number)

for _ in range(1, 6):
    print("Hello cohort 72")

for number in range(0, 10, 2):
    print(number)

print("loop is done")

# looping through a list

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
for fruit in fruits:
    print(fruit)

for index in enumerate(fruits):
    print(f"{index} {fruits}") # prints index and value as a tuple   


#list of dictionaries
students = [
    {"name": "Alice", "age": 20, "is a student": True},
    {"name": "Bob", "age": 22, "is a student": False},
    {"name": "Charlie", "age": 23, "is a student": False}
]

# looping through a list of dictionaries
for student in students:
    print(student)

for student in students:
    print(f"Name: {student['name']}, Age: {student['age']}, Is a student: {student['is a student']}")

# create a function that takes a list of dictionaries and prints the name and age of each student
def show_students():
    for student in students:
        print(f"Name: {student['name']}, Age: {student['age']}")

show_students() # execute the function

# create a function show is active
def show_is_active():
    for student in students:
        if student["is_active"] == True:
            print(f"Name: {student['name']}, Age: {student['age']}")

show_is_active() # execute the function