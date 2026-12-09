 # create
student = {
    "first_name": "John",
    "last_name": "Doe",
    "age": 20,
    "grade": "A"
} # dictionary

print(student["first_name"]) # John
print(student["last_name"]) # Doe
print(student["age"]) # 20
print(student["grade"]) # A
# print(student["major"]) # KeyError: 'major' (key does not exist)

print(student.get("first_name")) # John
print(student.get("last_name")) # Doe
print(student.get("age")) # 20
print(student.get("grade")) # A
print(student.get("major")) # None

last_name_value = student.get("last_name")
print(last_name_value) # Doe

print(student.get("major", "Undeclared")) # Not Found (default value if key does not exist)

# adding new items to the dictionary
student["graduation_year"] = 2027
print(student["graduation_year"]) # 2027

# xxxx
student["age"] = 21 # update value
print(student["age"]) # 21

# removing items from the dictionary
student.pop("grade") # remove item by key
print(student) # {'first_name': 'John', 'last_name': 'Doe', 'age': 21, 'graduation_year': 2027}

del student["graduation_year"] # remove item by key
print(student) # {'first_name': 'John', 'last_name': 'Doe', 'age': 21}

# clearing the dictionary
student.clear() # remove all items from the dictionary
print(student) # {}

"""
mini-challenge

1 create a dictionary called "song" with keys: title, artist, duration
2 print the title value
3 add a new key album
4 update duratioon to a new value
5 remove album
print the dictonary length using len()
"""

song = {
    "title": "Shape of You",
    "artist": "Ed Sheeran",
    "duration": 3.53
}
print(song["title"]) # Shape of You
song["album"] = "÷"
print(song["album"]) # ÷
song["duration"] = 3.54
print(song["duration"]) # 3.54
del song["album"]
print(len(song)) # 3

