print("----- if/elif/else -----\n") #to run type python3 and file name or drag file over

# Example 1
money = 15

if money >= 10:
    print("You can buy a coffee")
else:
    print("You can not buy a coffee")

# Example 2
age = int(input("enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are too young to vote.")

# Example 3
score = int(input("Enter class score: "))

if score >= 95: #can add: and / or for complex 
    print("Grade: A+")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: Fail")

# Example 4
secret_word = "python"

user_guess = input("Guess the secret word: ")

if user_guess == secret_word:
    print("Hell yeah!")
else:
    print("Nah Bro...")

# ----- Functions -----
print("\n-- Functions --\n")
# Example 1
def say_hello():
    print("Hello, welcome to Python")

say_hello() # paraenthesis is nees to call functions


# ----- Parameters -----
# Example 2

def say_hi(name): # <- parameter
    print(f"Hello, {name}!")

say_hi("Thai") # <- arguement
say_hi("Em")

# Example 3.             default
def say_welcome(username="user"):
    print(f"Welcome, {username} to python!")

say_welcome("Steve")

# Example 4

def print_full_name(first_name, last_name):
    print(f"Hello, {first_name} {last_name}!")

print_full_name("That", "Guy")

# Example 5
# defining the function
def print_course_information(course_name, professor_name):
    print(F"The course {course_name} is taught by {professor_name}.")

# getting tehh value using teh function input() from python
course = input("Enter the course name: ")
professor = input("Enter the professor name: ")

# calling the function and sending 2 arguments
print_course_information(course, professor)