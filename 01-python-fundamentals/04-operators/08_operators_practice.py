# Chapter 4 - Operators
# File 8: Combined operator practice

# Exercise 1: Calculate the area and perimeter of a rectangle.
length = 8
width = 5
area = length * width
perimeter = 2 * (length + width)
print("Area:", area)
print("Perimeter:", perimeter)

# Exercise 2: Check whether a number is divisible by both 3 and 5.
number = 30
print(number % 3 == 0 and number % 5 == 0)

# Exercise 3: Determine whether a person is in an age range.
age = 28
print(18 <= age <= 60)

# Exercise 4: Membership in a collection.
available_colors = ["red", "green", "blue"]
selected_color = "green"
print(selected_color in available_colors)

# Exercise 5: Update a wallet balance.
balance = 100
balance += 50
balance -= 20
print("Balance:", balance)

# Exercise 6: Compare two values and inspect object identity.
left = [4, 5]
right = [4, 5]
print("Same values:", left == right)
print("Same object:", left is right)

# Try these independently:
# 1. Read two numbers and display sum, difference, product,
#    quotient, floor quotient, and remainder.
# 2. Check whether a year is divisible by 4 and not by 100,
#    unless it is also divisible by 400 (leap-year logic).
# 3. Use bitwise AND to check whether an integer is odd or even.
# 4. Predict the output of: 2 + 3 * 4 ** 2 // 5.
