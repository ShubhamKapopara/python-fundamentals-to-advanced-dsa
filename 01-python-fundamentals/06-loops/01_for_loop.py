# Chapter 6 - For Loops

# A for loop visits each item in an iterable.
# An iterable is an object whose items can be visited one at a time.

# 1. Loop through a string
for character in "Python":
    print(character)

print("---")

# 2. Loop through a list
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

print("---")

# 3. Loop through a tuple
coordinates = (10, 20, 30)

for coordinate in coordinates:
    print(coordinate)

print("---")

# 4. Loop through a dictionary
student = {"name": "Alex", "age": 21, "grade": "A"}

# By default, iterating over a dictionary gives its keys.
for key in student:
    print(key, student[key])

print("---")

# 5. Use enumerate() to get an index and an item.
for index, fruit in enumerate(fruits):
    print(index, fruit)

# 6. Use a loop to calculate a total.
numbers = [10, 20, 30, 40]
total = 0

for number in numbers:
    total += number

print("Total:", total)

# Complexity:
# Visiting n items takes O(n) time if each operation is O(1).
# The total variable uses O(1) auxiliary space.
