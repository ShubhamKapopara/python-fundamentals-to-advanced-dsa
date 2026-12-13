# Chapter 8: Lists in Python
# File: 02_list_creation.py
# Topic: Different Ways to Create Lists

# --------------------------------------------------
# 1. Create a list using square brackets []
# --------------------------------------------------
# This is called a list literal.
numbers = [10, 20, 30, 40, 50]
print(numbers)

names = ["Alex", "Sam", "Jordan"]
print(names)

# --------------------------------------------------
# 2. Create an empty list
# --------------------------------------------------
# Method 1: Empty list literal (most common)
empty_list = []
print(empty_list)

# Method 2: list() constructor
another_empty_list = list()
print(another_empty_list)

# Both variables contain an empty list.
print(type(empty_list))  # <class 'list'>

# --------------------------------------------------
# 3. Create a list with mixed data types
# --------------------------------------------------
student = ["Alex", 25, 3.89, True]
print(student)

# --------------------------------------------------
# 4. Create a list using the list() constructor
# --------------------------------------------------
# list() converts an iterable into a new list.
# An iterable is an object whose elements can be visited one by one.

# Convert a string into a list of characters.
letters = list("Python")
print(letters)  # ['P', 'y', 't', 'h', 'o', 'n']

# Convert a tuple into a list.
coordinates = list((10, 20, 30))
print(coordinates)  # [10, 20, 30]

# Convert a range into a list.
numbers_from_range = list(range(5))
print(numbers_from_range)  # [0, 1, 2, 3, 4]

# --------------------------------------------------
# 5. Create a list using range()
# --------------------------------------------------
# range(stop): starts at 0 and stops before stop.
zero_to_four = list(range(5))
print(zero_to_four)  # [0, 1, 2, 3, 4]

# range(start, stop): starts at start and stops before stop.
one_to_five = list(range(1, 6))
print(one_to_five)  # [1, 2, 3, 4, 5]

# range(start, stop, step): moves by step each time.
even_numbers = list(range(2, 11, 2))
print(even_numbers)  # [2, 4, 6, 8, 10]

# --------------------------------------------------
# 6. Important: range() and list(range()) are different
# --------------------------------------------------
sequence = range(5)
print(sequence)        # range(0, 5)
print(list(sequence))  # [0, 1, 2, 3, 4]

# range() creates a range object.
# list(range()) creates a list containing those values.

# --------------------------------------------------
# 7. Create a list from another list
# --------------------------------------------------
original = [100, 200, 300]
copied_values = list(original)

print(original)
print(copied_values)

# list(original) creates a separate, shallow list.
# We will study list copying in more detail later.

# --------------------------------------------------
# 8. Common syntax summary
# --------------------------------------------------
# values = [1, 2, 3]          # List literal
# values = []                # Empty list
# values = list()            # Empty list using constructor
# values = list("cat")       # Convert string to characters
# values = list((1, 2, 3))   # Convert tuple to list
# values = list(range(5))     # Convert range to list

# --------------------------------------------------
# Time and Space Complexity
# --------------------------------------------------
# Creating a list with n elements stores n references:
# Time Complexity: O(n)
# Space Complexity: O(n)
#
# Creating an empty list:
# Time Complexity: O(1)
# Space Complexity: O(1) auxiliary space (ignoring fixed object overhead)

# --------------------------------------------------
# Practice
# --------------------------------------------------
# 1. Create a list of five numbers using square brackets.
# 2. Create an empty list using both methods.
# 3. Convert the string "Python" into a list.
# 4. Convert the tuple (5, 10, 15) into a list.
# 5. Create a list containing numbers from 1 to 10 using range().
# 6. Create a list containing even numbers from 2 to 20.
# 7. Explain the difference between range(5) and list(range(5)).
