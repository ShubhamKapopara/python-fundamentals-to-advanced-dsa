# Chapter 6 - While Loops

# A while loop repeats as long as its condition is True.

# 1. Basic counter
count = 1

while count <= 5:
    print(count)
    count += 1  # Update the counter so the condition eventually becomes False.

print("---")

# 2. Count backwards
number = 5

while number >= 1:
    print(number)
    number -= 1

print("---")

# 3. Accumulate a total
number = 1
total = 0

while number <= 5:
    total += number
    number += 1

print("Total:", total)

print("---")

# 4. Process each digit of a positive integer.
value = 4827
remaining = value

while remaining > 0:
    digit = remaining % 10
    print("Digit:", digit)
    remaining //= 10

print("---")

# 5. Input validation example (uncomment to run interactively).
# age = int(input("Enter an age between 1 and 120: "))
#
# while age < 1 or age > 120:
#     print("Invalid age.")
#     age = int(input("Enter an age between 1 and 120: "))
#
# print("Accepted age:", age)

# Warning: a loop can run forever if its condition never becomes False.
# Always check whether the variables in the condition are updated correctly.

# Complexity:
# If the loop runs n times and its body is O(1), time is O(n).
# A fixed number of variables means O(1) auxiliary space.
