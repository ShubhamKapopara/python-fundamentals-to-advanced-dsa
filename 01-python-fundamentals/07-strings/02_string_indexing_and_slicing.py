# Chapter 7: Strings in Python
# File 2: String Indexing and Slicing

word = "Python"

# Positive indexes start at 0.
print(word[0])  # P
print(word[1])  # y
print(word[5])  # n

# Negative indexes count backward from the end.
print(word[-1])  # n
print(word[-2])  # o

# Indexing outside the valid range raises IndexError.
# print(word[6])

# Slice syntax: string[start:stop:step]
# The start is included; the stop is excluded.
print(word[1:4])  # yth
print(word[:3])   # Pyt
print(word[3:])   # hon
print(word[:])    # Python

# A step controls how many positions to skip.
print(word[::2])   # Pto
print(word[1::2])  # yhn

# A negative step moves from right to left.
print(word[::-1])  # nohtyP

# Slices are forgiving when boundaries exceed the string length.
print(word[0:100])  # Python

message = "Programming"
print("First four:", message[:4])
print("Last four:", message[-4:])
print("Every second character:", message[::2])
print("Reversed:", message[::-1])
