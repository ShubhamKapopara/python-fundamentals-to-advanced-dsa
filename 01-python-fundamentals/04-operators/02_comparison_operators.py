# Chapter 4 - Operators
# File 2: Comparison operators

x = 10
y = 20

print(x == y)  # Equal to
print(x != y)  # Not equal to
print(x > y)   # Greater than
print(x < y)   # Less than
print(x >= y)  # Greater than or equal to
print(x <= y)  # Less than or equal to

# Comparisons produce Boolean values: True or False.
print(type(x < y))

# Comparisons can be chained.
age = 22
print(18 <= age <= 65)  # True
# This is equivalent to: age >= 18 and age <= 65

# Strings are compared lexicographically (by Unicode code points).
print("apple" < "banana")  # True

# Be careful when comparing floating-point calculations.
print(0.1 + 0.2 == 0.3)  # False on typical Python floats
