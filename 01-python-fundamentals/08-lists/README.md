# Chapter 8: Lists in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what a list is and why lists are used.
- Create lists using list literals and the `list()` constructor.
- Create empty lists and lists from other iterables.
- Store multiple values in a single list.
- Understand that lists are ordered and mutable.
- Recognize that lists can contain duplicate values and different data types.
- Understand how list length is determined using `len()`.
- Access list elements using positive and negative indexes.
- Access elements in nested lists.
- Check whether an index is valid before accessing an element.

## Practice Files

| File | Topic |
|---|---|
| `01_list_basics.py` | Introduction to lists, list properties, data types, length, and indexing |
| `02_list_creation.py` | Creating lists with literals, empty lists, `list()`, strings, tuples, and `range()` |
| `03_accessing_list_elements.py` | Positive and negative indexing, variables as indexes, IndexError, safe access, and nested lists |

## Questions and Answers

Use these questions to prepare for beginner-level Python interviews. Try explaining each answer in your own words before reviewing it.

### 1. What is a list in Python?

A list is a built-in data type used to store multiple items in a single variable. Lists are ordered, mutable, and allow duplicate values.

```python
numbers = [10, 20, 30, 40]
```

### 2. Are Python lists ordered?

Yes. Lists maintain the order in which elements are inserted. Each element has a position (index), starting at index `0`.

### 3. Are Python lists mutable?

Yes. Mutable means that a list can be changed after it is created. You can update, add, or remove elements.

### 4. Can a list contain duplicate values?

Yes. A list can contain the same value more than once.

```python
numbers = [10, 20, 10, 30]
```

### 5. Can a list store different data types?

Yes. A list can contain values of different data types, including integers, strings, floats, and Boolean values.

```python
items = [25, "Python", 5.7, True]
```

### 6. How do you find the length of a list?

Use the built-in `len()` function. It returns the number of elements in the list.

```python
items = ["red", "green", "blue"]
print(len(items))  # 3
```

### 7. What is list indexing?

Indexing is the process of accessing an element by its position. Positive indexing starts at `0` from the beginning, while negative indexing starts at `-1` from the end.

```python
languages = ["Python", "Java", "C++"]

print(languages[0])   # Python
print(languages[-1])  # C++
```

### 8. What happens if you access an index that does not exist?

Python raises an `IndexError`.

```python
numbers = [10, 20, 30]
# print(numbers[5])  # IndexError: list index out of range
```

### 9. What are the ways to create a list?

You can use square brackets (a list literal) or the `list()` constructor.

```python
numbers = [10, 20, 30]
empty_list = []
also_empty = list()
from_range = list(range(5))
```

### 10. What does the `list()` constructor do?

The `list()` constructor creates a list from an iterable, such as a string, tuple, set, or range. It creates a new list containing the iterable's elements.

```python
letters = list("cat")       # ['c', 'a', 't']
coordinates = list((2, 4))  # [2, 4]
```

### 11. What is the difference between `[]` and `list()`?

Both can create an empty list. Square brackets are the most common and direct syntax. `list()` is useful when converting an iterable into a list.

### 12. What is positive indexing in Python?

Positive indexing accesses elements from the beginning of a list. The first element is at index `0`.

```python
colors = ["red", "green", "blue"]
print(colors[0])  # red
```

### 13. What is negative indexing?

Negative indexing accesses elements from the end of a list. The last element is at index `-1`.

```python
colors = ["red", "green", "blue"]
print(colors[-1])  # blue
```

### 14. What is the difference between `my_list[0]` and `my_list[-1]`?

`my_list[0]` accesses the first element. `my_list[-1]` accesses the last element.

### 15. How can you avoid an IndexError?

Check that the index is within the valid range before accessing the element. For positive indexes, use `0 <= index < len(my_list)`. To allow negative indexes too, use `-len(my_list) <= index < len(my_list)`.

```python
if 0 <= index < len(numbers):
    print(numbers[index])
else:
    print("Index does not exist")
```

### 16. How do you access an element inside a nested list?

Use more than one index. The first index selects the inner list, and the next index selects an element inside it.

```python
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][1])  # 5
```

### 17. What is the time complexity of accessing a list element by index?

It is `O(1)`, or constant time, because Python can directly access the element using its index.

## Quick Interview Revision

| Question | Key point |
|---|---|
| What is a list? | A collection that stores multiple items |
| Is a list ordered? | Yes |
| Is a list mutable? | Yes |
| Does a list allow duplicates? | Yes |
| Can a list store mixed data types? | Yes |
| What does `len()` return? | Number of elements |
| What is the first positive index? | `0` |
| What is the first negative index? | `-1` |
| What error occurs for an invalid index? | `IndexError` |
| How can you create a list? | List literal `[]` or `list()` |
| What does `list(iterable)` do? | Converts an iterable into a new list |
| What is positive indexing? | Accessing from the beginning, starting at `0` |
| What is negative indexing? | Accessing from the end, starting at `-1` |
| What is nested-list access? | Use multiple indexes, e.g. `matrix[1][1]` |
| What is index-access time complexity? | `O(1)` |
