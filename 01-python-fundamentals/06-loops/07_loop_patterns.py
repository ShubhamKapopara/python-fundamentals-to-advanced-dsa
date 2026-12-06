# Chapter 6 - Loop Patterns

# Pattern 1: Square
for row in range(4):
    for column in range(4):
        print("*", end=" ")
    print()

print("---")

# Pattern 2: Increasing triangle
for row in range(1, 6):
    for column in range(row):
        print("*", end=" ")
    print()

print("---")

# Pattern 3: Decreasing triangle
for row in range(5, 0, -1):
    for column in range(row):
        print("*", end=" ")
    print()

print("---")

# Pattern 4: Number triangle
for row in range(1, 6):
    for number in range(1, row + 1):
        print(number, end=" ")
    print()

print("---")

# Pattern 5: Repeated row number
for row in range(1, 6):
    for column in range(row):
        print(row, end=" ")
    print()

# Practice:
# 1. Print an inverted number triangle.
# 2. Print a right-aligned star triangle.
# 3. Print a multiplication grid.
# 4. Print a pyramid using spaces and stars.

# Complexity:
# A pattern with n rows and up to n columns per row generally
# performs O(n^2) print operations.
