# Chapter 6 - The else Clause in Loops

# A loop's else block runs if the loop finishes normally.
# It does not run when that loop is terminated by break.

# 1. for loop completes normally
for number in range(3):
    print(number)
else:
    print("The for loop completed.")

print("---")

# 2. for loop exits with break
for number in range(5):
    if number == 2:
        print("Found 2.")
        break
    print(number)
else:
    print("This message will not run.")

print("---")

# 3. while loop completes because its condition becomes False
count = 1

while count <= 3:
    print(count)
    count += 1
else:
    print("The while loop completed.")

print("---")

# 4. Search example: use loop else to report that no match was found.
numbers = [4, 8, 12, 16]
target = 10

for number in numbers:
    if number == target:
        print("Target found.")
        break
else:
    print("Target not found.")

# Important:
# The else clause belongs to the loop, not to the if statement.
# A continue statement does not prevent the loop's else from running.
