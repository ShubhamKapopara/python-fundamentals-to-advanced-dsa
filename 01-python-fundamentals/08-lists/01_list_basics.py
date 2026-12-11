# Chapter 8: Lists in Python
# File: 01_list_basics.py
# Topic: Introduction to Lists, Properties, Length, and Indexing

# --------------------------------------------------
# 1. What is a list?
# --------------------------------------------------
# A list stores multiple values in one variable.
# Lists are written using square brackets [].

numbers = [10, 20, 30, 40, 50]
print(numbers)

# --------------------------------------------------
# 2. A list can contain different data types
# --------------------------------------------------
mixed_items = [25, "Python", 5.7, True]
print(mixed_items)

# --------------------------------------------------
# 3. Lists allow duplicate values
# --------------------------------------------------
duplicate_numbers = [10, 20, 10, 30, 20]
print(duplicate_numbers)

# --------------------------------------------------
# 4. Lists can contain another list (nested list)
# --------------------------------------------------
nested_list = [10, 20, ["Python", "Java"], 40]
print(nested_list)

# --------------------------------------------------
# 5. Find the number of elements using len()
# --------------------------------------------------
languages = ["Python", "Java", "C++"]
print(len(languages))  # 3

# len() counts top-level elements.
# The nested list below is counted as one element.
values = [10, 20, [30, 40], 50]
print(len(values))  # 4

# --------------------------------------------------
# 6. Positive indexing (starts from 0)
# --------------------------------------------------
colors = ["red", "green", "blue", "yellow"]

print(colors[0])  # red
print(colors[1])  # green
print(colors[2])  # blue
print(colors[3])  # yellow

# --------------------------------------------------
# 7. Negative indexing (starts from -1)
# --------------------------------------------------
print(colors[-1])  # yellow
print(colors[-2])  # blue
print(colors[-3])  # green
print(colors[-4])  # red

# --------------------------------------------------
# 8. List is mutable (we will explore modification later)
# --------------------------------------------------
# Lists can be changed after creation.
# Example:
colors[0] = "black"
print(colors)  # ['black', 'green', 'blue', 'yellow']

# --------------------------------------------------
# 9. Check the data type
# --------------------------------------------------
print(type(colors))  # <class 'list'>

# --------------------------------------------------
# 10. Example using personal-style data
# --------------------------------------------------
student = ["Alex", 25, "Chicago", 3.89]
print(student)
print("Name:", student[0])
print("Age:", student[1])
print("City:", student[2])
print("GPA:", student[3])

# --------------------------------------------------
# Practice
# --------------------------------------------------
# 1. Create a list containing five favorite foods.
# 2. Create a list containing an integer, string, float, and Boolean.
# 3. Print the first and last elements of your list.
# 4. Find the length of your list using len().
# 5. Change one element and print the updated list.
