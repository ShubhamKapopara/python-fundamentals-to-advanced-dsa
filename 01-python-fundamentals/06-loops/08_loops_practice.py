# Chapter 6 - Loops Practice
# Try solving each exercise before checking a solution.

# Exercise 1: Print numbers from 1 to 10.
for number in range(1, 11):
    print(number)

print("---")

# Exercise 2: Print all even numbers from 1 to 20.
for number in range(1, 21):
    if number % 2 == 0:
        print(number)

print("---")

# Exercise 3: Calculate the sum of numbers from 1 to n.
n = 5
total = 0

for number in range(1, n + 1):
    total += number

print("Sum:", total)

print("---")

# Exercise 4: Calculate the factorial of a non-negative integer.
n = 5
factorial = 1

for number in range(1, n + 1):
    factorial *= number

print("Factorial:", factorial)

print("---")

# Exercise 5: Count the digits in a positive integer.
number = 58321
remaining = number
digit_count = 0

if remaining == 0:
    digit_count = 1
else:
    while remaining > 0:
        digit_count += 1
        remaining //= 10

print("Digit count:", digit_count)

print("---")

# Exercise 6: Reverse the digits of a positive integer.
number = 12345
remaining = number
reversed_number = 0

while remaining > 0:
    digit = remaining % 10
    reversed_number = reversed_number * 10 + digit
    remaining //= 10

print("Reversed:", reversed_number)

print("---")

# Exercise 7: Search for a target using a loop and break.
values = [12, 7, 19, 4, 25]
target = 19

for value in values:
    if value == target:
        print("Found:", target)
        break
else:
    print("Target not found.")

# Additional exercises (solve independently):
# 8. Print the multiplication table of a number.
# 9. Check whether a number is prime.
# 10. Generate the first n Fibonacci numbers.
# 11. Find the largest number in a list without using max().
# 12. Count vowels in a string.
# 13. Print a pyramid and an inverted pyramid.
# 14. Keep asking for input until the user enters "quit".

# Complexity analysis:
# - Summing n values: O(n) time, O(1) auxiliary space.
# - Factorial loop: O(n) time, O(1) auxiliary space.
# - Counting digits by repeatedly dividing by 10: O(log n) time,
#   O(1) auxiliary space, where n is the numeric value.
# - Reversing digits this way: O(log n) time, O(1) auxiliary space.
# - Searching a list of n values: O(n) worst-case time, O(1) extra space.
#
# Auxiliary space counts extra memory used by the algorithm and
# excludes the input data itself.
