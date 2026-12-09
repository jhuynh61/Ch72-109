# Example 1
my_list = [10, 20, 30, 40, 50] # list of integers

print(my_list)

# Example 2
fruits = ["apple", "banana", "cherry", "kiwi", "mango"] # list of strings
#          [0]      [1]        [2]      [3]     [4]
#         [-5]     [-4]       [-3]     [-2]    [-1]
print(fruits)

print(fruits[0]) # apple
print(fruits[1]) # banana
print(fruits[2]) # cherry
print(fruits[3]) # kiwi
print(fruits[4]) # mango
print(fruits[-1]) # mango
print(fruits[-2]) # kiwi
print(fruits[-3]) # cherry
print(fruits[-4]) # banana
print(fruits[-5]) # apple

# Slicing Lists
print(fruits[0:3]) # ['apple', 'banana', 'cherry'] # items from index 0 to 2 (3 is not included)
print(fruits[1:4]) # ['banana', 'cherry', 'kiwi'] # first 2 elements
print(fruits[2:5]) # ['cherry', 'kiwi', 'mango'] # from index 1 to the end of the list

#list length
print(len(fruits))

# adding items
fruits.append("orange") # add to the end of the list
print(fruits)

fruits.insert(1, "grape") # add to a specific index
print(fruits) # ['apple', 'grape', 'banana', 'cherry', 'kiwi', 'mango', 'orange']

fruits.insert(0, "strawberry") # add to the beginning of the list
print(fruits) # ['strawberry', 'apple', 'grape', 'banana', 'cherry', 'kiwi', 'mango', 'orange']

fruits[1] = "blueberry" # change an item in the list
print(fruits) # ['strawberry', 'blueberry', 'grape', 'banana', 'cherry', 'kiwi', 'mango', 'orange']

del fruits[2] # delete an item in the list
print(fruits) # ['strawberry', 'blueberry', 'banana', 'cherry', 'kiwi', 'mango', 'orange']

fruits.remove("kiwi") # remove an item in the list by value
print(fruits) # ['strawberry', 'blueberry', 'banana', 'cherry', 'mango', 'orange']

fruits.pop() # remove the last item in the list
print(fruits) # ['strawberry', 'blueberry', 'banana', 'cherry', 'mango']

#--------Tuples--------
# Example 1
print("\n-- Tuples --\n")

my_tuple = ("apple", "banana", "cherry") # tuple of strings
print(my_tuple)

print(my_tuple[0]) # apple
print(my_tuple[1]) # banana
print(my_tuple[2]) # cherry

# Example 2
new_tuple = ("watermelon", "pineapple", "mango") # tuple of strings
print(new_tuple)
print(type(new_tuple)) # <class 'tuple'>

#------Sets------
# Example 1
print("\n-- Sets --\n")
fruits = {"apple", "banana", "cherry"} # set of strings
print(fruits)

fruits.add("kiwi") # add an item to the set
fruits.add("mango") # add an item to the set
print(fruits)

fruits.update(["orange", "grape"]) # add multiple items to the set
print(fruits)

# remove an item from the set
fruits.discard("banana") # remove an item from the set
print(fruits)



#------Python Collections Comparison Table------

print("\n-- Python Collections Comparison Table --\n")

print("Data Structure | Syntax Example       | Ordered | Mutable | Allows Duplicates | Access Method")
print("---------------|----------------------|---------|---------|-------------------|--------------")
print("List           | [10, 20, 30]         | Yes     | Yes     | Yes               | Index")
print("Dictionary     | {'name': 'John'}     | Yes     | Yes     | Values only       | Key")
print("Set            | {10, 20, 30}         | No      | Yes     | No                | Iteration")
print("Tuple          | (10, 20, 30)         | Yes     | No      | Yes               | Index")