# Chapter 6 - Nested Loops

# A nested loop is a loop inside another loop.

# 1. Print every row-column pair.
for row in range(1, 4):
    for column in range(1, 4):
        print(f"({row}, {column})", end=" ")
    print()

print("---")

# 2. Multiplication table
for number in range(1, 4):
    for multiplier in range(1, 6):
        print(f"{number} x {multiplier} = {number * multiplier}")
    print()

print("---")

# 3. Rectangle pattern
rows = 3
columns = 5

for row in range(rows):
    for column in range(columns):
        print("*", end=" ")
    print()

print("---")

# 4. Right triangle pattern
for row in range(1, 6):
    for column in range(row):
        print("*", end=" ")
    print()

# Complexity:
# If the outer loop runs n times and the inner loop runs m times
# per outer iteration, the inner body executes n * m times: O(n * m).
# If both run n times, the time complexity is O(n^2).
# These examples use a fixed number of loop variables: O(1) auxiliary space.
