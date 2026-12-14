# Chapter 8: Lists in Python
# Topic 3: Accessing List Elements and Indexing

# --------------------------------------------------
# 1. Positive Indexing
# --------------------------------------------------

# Positive indexing starts from 0 (the first element).
fruits = ["apple", "banana", "mango", "orange"]

print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])
print("Third fruit:", fruits[2])
print("Fourth fruit:", fruits[3])

# General syntax:
# list_name[index]


# --------------------------------------------------
# 2. Negative Indexing
# --------------------------------------------------

# Negative indexing starts from -1 (the last element).
print("Last fruit:", fruits[-1])
print("Second-last fruit:", fruits[-2])
print("Third-last fruit:", fruits[-3])
print("First fruit using negative index:", fruits[-4])

# Positive and negative indexes refer to the same elements:
# fruits[0]  == fruits[-4]
# fruits[1]  == fruits[-3]
# fruits[2]  == fruits[-2]
# fruits[3]  == fruits[-1]


# --------------------------------------------------
# 3. Accessing an Element Using a Variable
# --------------------------------------------------

numbers = [10, 20, 30, 40, 50]

index = 2
print("Element at index", index, ":", numbers[index])

# The value stored in index is used as the list position.


# --------------------------------------------------
# 4. IndexError
# --------------------------------------------------

# A list with 5 elements has valid positive indexes 0 to 4.
# It has valid negative indexes -5 to -1.

print("Last number:", numbers[4])

# Uncomment the next line to see an IndexError:
# print(numbers[5])

# An index outside the valid range raises IndexError.


# --------------------------------------------------
# 5. Checking an Index Before Accessing
# --------------------------------------------------

index = 4

if 0 <= index < len(numbers):
    print("Safe access:", numbers[index])
else:
    print("Index does not exist")

# For an index that may be positive OR negative:
index = -2

if -len(numbers) <= index < len(numbers):
    print("Safe access with positive/negative index:", numbers[index])
else:
    print("Index does not exist")


# --------------------------------------------------
# 6. Accessing Elements in a Nested List
# --------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Second inner list:", matrix[1])
print("Value 5:", matrix[1][1])

# matrix[1] selects [4, 5, 6].
# matrix[1][1] selects the element at index 1 inside that inner list.


# --------------------------------------------------
# 7. Useful Syntax Summary
# --------------------------------------------------

# my_list[0]       -> first element
# my_list[1]       -> second element
# my_list[-1]      -> last element
# my_list[-2]      -> second-last element
# my_list[i]       -> element at the index stored in variable i
# my_list[1][0]    -> element inside a nested list


# --------------------------------------------------
# 8. Time and Space Complexity
# --------------------------------------------------

# Accessing a list element by index: O(1) time.
# Extra space for a simple indexed access: O(1).
# len(my_list): O(1) time for a Python list.


# --------------------------------------------------
# 9. Practice Tasks
# --------------------------------------------------

# Task 1: Create a list of five of your favorite foods.
#         Print the first, third, and last elements.

# Task 2: Create a list of numbers from 10 to 60.
#         Print the first and last elements using negative indexing.

# Task 3: Store an index in a variable and use it to access an element.

# Task 4: Write an if/else condition to check whether a positive index
#         exists before accessing the list.

# Task 5: Create a nested list and print one element from the inner list.

# Task 6: Explain why my_list[ len(my_list) ] raises IndexError.
