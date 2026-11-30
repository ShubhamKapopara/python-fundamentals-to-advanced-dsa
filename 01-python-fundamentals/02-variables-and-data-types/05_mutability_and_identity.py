# Chapter 2: Variables and Data Types
# File 5: Mutable vs. immutable objects; equality vs. identity

# Lists are mutable: their contents can be changed.
numbers = [1, 2, 3]
numbers.append(4)
numbers[0] = 100
print(numbers)

# Strings are immutable: characters cannot be changed in place.
word = "Python"
# word[0] = "J"  # Uncommenting this line raises TypeError.

# Reassignment is allowed; it makes the name refer to another string.
word = "J" + word[1:]
print(word)

# Two different lists can have equal values.
first = [1, 2, 3]
second = [1, 2, 3]

print(first == second)  # True: values are equal.
print(first is second)  # False: they are different objects.

# Assignment creates another reference to the same list.
third = first
print(first is third)  # True: both names refer to the same object.

third.append(4)
print(first)  # [1, 2, 3, 4] - the shared list was modified.
print(third)  # [1, 2, 3, 4]

# Use identity checking for None.
result = None
print(result is None)  # True
