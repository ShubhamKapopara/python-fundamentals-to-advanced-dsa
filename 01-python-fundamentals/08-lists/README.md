# Chapter 8: Lists in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what a list is and why lists are used.
- Create and identify Python lists.
- Store multiple values in a single list.
- Understand that lists are ordered and mutable.
- Recognize that lists can contain duplicate values and different data types.
- Understand how list length is determined using `len()`.
- Access list elements using positive and negative indexes.

## Practice Files

| File | Topic |
|---|---|
| `01_list_basics.py` | Introduction to lists, list properties, data types, length, and indexing |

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
