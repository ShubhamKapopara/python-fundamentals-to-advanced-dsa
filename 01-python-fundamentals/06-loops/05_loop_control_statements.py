# Chapter 6 - Loop Control Statements

# 1. break: exit the nearest enclosing loop.
for number in range(1, 8):
    if number == 5:
        break
    print(number)

print("---")

# 2. continue: skip the rest of the current iteration.
for number in range(1, 8):
    if number % 2 == 0:
        continue
    print(number)  # Prints odd numbers only.

print("---")

# 3. pass: placeholder that performs no operation.
for number in range(3):
    if number == 1:
        pass  # Add logic here later.
    print(number)

print("---")

# 4. break in a while loop
count = 1

while True:
    print(count)
    if count == 3:
        break
    count += 1

# Remember:
# break    -> exit the loop
# continue -> move to the next iteration
# pass     -> do nothing
