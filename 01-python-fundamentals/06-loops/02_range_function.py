# Chapter 6 - The range() Function

# range(stop): starts at 0 and stops before stop.
for number in range(5):
    print(number)

print("---")

# range(start, stop): stop is excluded.
for number in range(2, 7):
    print(number)

print("---")

# range(start, stop, step): step controls the increment.
for number in range(0, 11, 2):
    print(number)

print("---")

# A negative step counts backwards.
for number in range(5, 0, -1):
    print(number)

print("---")

# range() can be converted to a list for inspection.
numbers = list(range(1, 6))
print(numbers)

# A step of zero is invalid and raises ValueError.
# for number in range(1, 5, 0):
#     print(number)

# Practice:
# 1. Print numbers from 1 to 20.
# 2. Print multiples of 5 from 5 to 50.
# 3. Print numbers from 10 down to 1.
# 4. Find the sum of numbers from 1 to 100.

# Complexity:
# A loop over n values takes O(n) time when its body is O(1).
# range() represents the sequence compactly; creating it uses O(1) space.
