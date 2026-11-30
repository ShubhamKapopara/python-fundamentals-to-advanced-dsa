# Chapter 2: Variables and Data Types
# File 1: Variables, assignment, identifiers, and naming conventions

# A variable name refers to an object.
name = "Alex"
age = 25
height = 1.75
is_learning_python = True

print(name)
print(age)
print(height)
print(is_learning_python)

# Check the type of each object.
print(type(name))
print(type(age))
print(type(height))
print(type(is_learning_python))

# Python variable names are case-sensitive.
score = 90
Score = 100

print(score)
print(Score)

# Multiple assignment.
first_name, last_name = "Alex", "Morgan"
print(first_name, last_name)

# Assign the same value to multiple names.
x = y = z = 0
print(x, y, z)

# Valid identifier examples:
student_name = "Sam"
age2 = 20
_total = 50

# Invalid identifiers (kept as comments):
# 2age = 20          # Cannot begin with a digit.
# student name = "A" # Cannot contain spaces.
# class = "Python"   # A keyword cannot be used as an identifier.
