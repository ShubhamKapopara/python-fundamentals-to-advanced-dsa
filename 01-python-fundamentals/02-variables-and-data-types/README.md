# Chapter 2: Variables and Data Types

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what a variable is and how assignment works in Python.
- Create variables using valid identifiers and follow naming conventions.
- Recognize Python keywords and distinguish them from identifiers.
- Understand dynamic typing and how a variable can refer to objects of different types.
- Identify Python's common built-in data types: `int`, `float`, `complex`, `str`, `bool`, and `NoneType`.
- Check an object's type with `type()`.
- Convert values between compatible data types.
- Explain the difference between mutable and immutable objects.
- Understand the difference between equality (`==`) and identity (`is`).

## Topics

1. Variables and assignment
2. Identifiers and naming conventions
3. Python keywords
4. Dynamic typing
5. Numeric types: `int`, `float`, and `complex`
6. Strings: `str`
7. Boolean values: `bool`
8. The `None` value and `NoneType`
9. Type checking with `type()`
10. Type conversion and casting
11. Mutable and immutable objects
12. Equality (`==`) vs. identity (`is`)

## Practice Files

| File | Topic |
|---|---|
| `01_variables_and_identifiers.py` | Variables, assignment, identifiers, and naming rules |
| `02_numeric_data_types.py` | Integers, floating-point numbers, and complex numbers |
| `03_string_boolean_none.py` | Strings, booleans, and the `None` value |
| `04_type_checking_and_conversion.py` | `type()`, type conversion, and common conversion errors |
| `05_mutability_and_identity.py` | Mutable vs. immutable objects, equality, and identity |

Run a file from the repository root with:

```bash
python 01-python-fundamentals/02-variables-and-data-types/01_variables_and_identifiers.py
```

Depending on your installation, you may need to use `python3` instead of `python`.

---

## Concepts and Explanations

### 1. What is a variable?

A variable is a name that refers to an object in memory. You create or assign a variable with the assignment operator (`=`).

```python
age = 25
language = "Python"
price = 19.99

print(age)
print(language)
print(price)
```

In this example, the names `age`, `language`, and `price` refer to integer, string, and floating-point objects.

**Important:** In Python, `=` means assignment. It does not mean “equal to” in the mathematical sense. Use `==` to compare two values.

### 2. What are identifiers?

An identifier is a name used for a variable, function, class, or another program element.

Rules for identifiers:

- They can contain letters, digits, and underscores.
- They cannot begin with a digit.
- They cannot contain spaces.
- They cannot be a Python keyword.
- They are case-sensitive.
- Names beginning with an underscore are allowed, but some underscore conventions have special meanings.

Valid examples:

```python
student_name = "Alex"
age2 = 21
_total = 100
userScore = 95
```

Invalid examples:

```python
# 2age = 21       # Cannot start with a digit
# student name = "Alex"  # Cannot contain a space
# class = "Python" # 'class' is a keyword
```

### 3. What are Python keywords?

Keywords are reserved words with predefined meanings in Python syntax. They cannot be used as ordinary identifiers.

Examples include:

```python
if, else, elif, for, while, def, class, return,
True, False, None, and, or, not, import, try
```

You can inspect the complete keyword list for your Python version:

```python
import keyword

print(keyword.kwlist)
print(keyword.iskeyword("for"))   # True
print(keyword.iskeyword("score")) # False
```

### 4. What is dynamic typing?

Python is dynamically typed. You do not declare a variable's type in advance. The type belongs to the object, and a variable name can be reassigned to refer to an object of another type.

```python
value = 100
print(type(value))  # <class 'int'>

value = "Hello"
print(type(value))  # <class 'str'>
```

Dynamic typing does not mean Python ignores types. Operations still follow type rules, and incompatible operations can raise errors.

### 5. What are Python's numeric data types?

Python has three commonly used built-in numeric types:

- **`int`:** Whole numbers, such as `10`, `-5`, and `0`. Python integers can grow beyond a fixed 32-bit or 64-bit range, subject to available memory.
- **`float`:** Floating-point numbers, such as `3.14` and `-0.5`. They represent approximate real numbers, so some decimal calculations may have tiny precision differences.
- **`complex`:** Numbers with real and imaginary parts, such as `2 + 3j`. Python uses `j` for the imaginary unit.

```python
whole_number = 42
decimal_number = 3.14
complex_number = 2 + 3j

print(type(whole_number))
print(type(decimal_number))
print(type(complex_number))
```

### 6. What is a string?

A string (`str`) is an immutable sequence of Unicode characters. Strings can be written with single quotes, double quotes, or triple quotes.

```python
first = 'Hello'
second = "Python"
message = """This is
a multi-line string."""

print(first)
print(second)
print(message)
```

String indexing, slicing, and methods are covered in more detail in the Strings chapter.

### 7. What is the Boolean data type?

The Boolean type (`bool`) has exactly two values: `True` and `False`. The capitalization matters.

```python
is_active = True
is_complete = False

print(type(is_active))
print(10 > 5)  # True
print(10 < 5)  # False
```

Boolean values are commonly produced by comparison and logical operations.

### 8. What is None in Python?

`None` is a special singleton value that represents the absence of a value or a value that has not been set.

```python
result = None

print(result)
print(type(result))  # <class 'NoneType'>
print(result is None)  # True
```

Use `is None` to check whether a value is `None`. Do not confuse `None` with `0`, `False`, or an empty string; they are different values.

### 9. How do you check a data type?

Use the built-in `type()` function to inspect an object's type.

```python
number = 10
text = "Hello"
status = True

print(type(number))
print(type(text))
print(type(status))
```

Use `isinstance()` when you want to test whether an object belongs to a type or one of its subclasses:

```python
print(isinstance(10, int))       # True
print(isinstance("Hello", str))  # True
```

### 10. What is type conversion?

Type conversion means converting a value from one data type to another.

**Explicit conversion** is performed by the programmer using functions such as:

- `int()`
- `float()`
- `str()`
- `bool()`
- `complex()`

```python
number_text = "25"
number = int(number_text)

price = 19
price_as_float = float(price)

score = 95
score_as_text = str(score)

print(number, type(number))
print(price_as_float, type(price_as_float))
print(score_as_text, type(score_as_text))
```

**Implicit conversion** can happen automatically in compatible operations. For example, adding an integer and a float produces a float:

```python
result = 10 + 2.5
print(result)        # 12.5
print(type(result))  # <class 'float'>
```

Not every conversion is possible. For example, `int("hello")` raises a `ValueError`.

### 11. What is the difference between mutable and immutable objects?

A mutable object can be changed after it is created. An immutable object cannot be changed after it is created.

Common examples:

| Type | Mutable or immutable? |
|---|---|
| `int` | Immutable |
| `float` | Immutable |
| `complex` | Immutable |
| `bool` | Immutable |
| `str` | Immutable |
| `tuple` | Immutable |
| `list` | Mutable |
| `dict` | Mutable |
| `set` | Mutable |

Example of a mutable list:

```python
numbers = [1, 2, 3]
numbers.append(4)

print(numbers)  # [1, 2, 3, 4]
```

Example of an immutable string:

```python
word = "Python"
# word[0] = "J"  # Raises TypeError

word = "J" + word[1:]  # Creates a new string and reassigns the name
print(word)  # Jython
```

### 12. What is the difference between == and is?

- `==` checks whether two objects have equal values.
- `is` checks whether two references point to the exact same object.

```python
first = [1, 2, 3]
second = [1, 2, 3]
third = first

print(first == second)  # True: values are equal
print(first is second)  # False: different list objects
print(first is third)   # True: same object
```

Use `==` for value comparison. Use `is` for identity checks, especially when checking for `None`.

---

## Interview Questions and Answers

Try answering each question aloud before reading the explanation. Interviewers may ask you to explain a concept, predict output, or identify an error.

### 1. What is a variable in Python?

A variable is a name that refers to an object. You assign an object to a name using `=`.

```python
count = 10
```

Here, `count` refers to the integer object `10`.

### 2. Does Python require variable declarations?

No. Python does not require a separate variable declaration or an explicit type declaration before assignment.

```python
message = "Welcome"
count = 5
```

The assignment creates the variable name binding.

### 3. What are the rules for naming variables?

A variable name may contain letters, digits, and underscores; it cannot start with a digit, contain spaces, or be a keyword. Names are case-sensitive. For readability, use descriptive `snake_case` names such as `total_price`.

### 4. What is the difference between a keyword and an identifier?

A **keyword** is a reserved word in Python, such as `if`, `for`, or `class`. An **identifier** is a name created by a programmer, such as `total`, `student_name`, or `calculate_sum`.

### 5. What is dynamic typing?

Dynamic typing means you do not declare a variable's type in advance. A variable can be reassigned to refer to objects of different types.

```python
item = 10
item = "ten"
```

The object currently referenced by `item` determines the result of `type(item)`.

### 6. What are the built-in numeric types in Python?

The main built-in numeric types are:

- `int` for integers
- `float` for floating-point numbers
- `complex` for complex numbers

Example: `7`, `7.5`, and `7 + 2j`.

### 7. What is the difference between int and float?

An `int` represents an integer without a fractional part. A `float` represents a floating-point value and can contain a fractional part.

```python
a = 10
b = 10.0

print(type(a))  # int
print(type(b))  # float
```

Although `10` and `10.0` compare as equal, they have different types.

### 8. What is a complex number in Python?

A complex number contains a real part and an imaginary part. Python uses `j` to represent the imaginary unit.

```python
number = 3 + 4j
print(number.real)  # 3.0
print(number.imag)  # 4.0
```

### 9. Is Python strongly typed?

Python is generally described as dynamically and strongly typed. Dynamic typing means types are determined at runtime rather than declared in advance. Strong typing means Python does not silently treat every unrelated type as interchangeable.

For example, `"5" + 2` raises a `TypeError`; you must convert one value explicitly.

### 10. What is the difference between type() and isinstance()?

`type(value)` returns the exact type of an object. `isinstance(value, SomeType)` checks whether the object is an instance of that type or a subclass.

```python
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()

print(type(dog) is Animal)       # False
print(isinstance(dog, Animal))   # True
```

### 11. What is type casting?

Type casting is another name commonly used for type conversion. It means converting a value into another type, often with functions such as `int()`, `float()`, and `str()`.

```python
value = "100"
converted_value = int(value)
print(converted_value + 50)  # 150
```

### 12. What is the difference between implicit and explicit type conversion?

**Implicit conversion** is performed automatically by Python in compatible operations, such as `10 + 2.5`, which produces a float.

**Explicit conversion** is requested by the programmer, such as `int("10")`.

### 13. What happens when you convert "10.5" directly to int?

`int("10.5")` raises a `ValueError` because the string is not a valid integer literal.

Convert it to a float first if that is the intended operation:

```python
value = int(float("10.5"))
print(value)  # 10
```

The conversion to `int` truncates the fractional part toward zero; it does not round to the nearest integer.

### 14. What is NoneType?

`NoneType` is the type of the special value `None`. It represents the absence of a value.

```python
result = None
print(type(result))  # <class 'NoneType'>
```

There is only one `None` object, so use `result is None` to check for it.

### 15. What is the difference between mutable and immutable data types?

Mutable objects can be modified after creation, while immutable objects cannot.

A list is mutable:

```python
items = [1, 2]
items.append(3)
print(items)  # [1, 2, 3]
```

A string is immutable:

```python
text = "cat"
# text[0] = "b"  # TypeError
text = "bat"     # Reassignment to a new string is allowed
```

### 16. Why are strings called immutable?

Once a string object is created, its characters cannot be changed in place. Operations that appear to modify a string create a new string object.

```python
word = "cat"
new_word = "b" + word[1:]

print(word)      # cat
print(new_word)  # bat
```

### 17. What is the difference between == and is?

`==` compares values. `is` compares object identity.

```python
a = [1, 2]
b = [1, 2]

print(a == b)  # True
print(a is b)  # False
```

Do not use `is` as a replacement for normal value comparison.

### 18. What is the output of this code?

```python
x = 10
y = 10.0

print(x == y)
print(type(x))
print(type(y))
```

Output:

```text
True
<class 'int'>
<class 'float'>
```

The values compare as equal, but their types are different.

### 19. What is the output of this code?

```python
value = 5
value = "Python"

print(value)
print(type(value))
```

Output:

```text
Python
<class 'str'>
```

The name `value` is reassigned to refer to a string object. This demonstrates dynamic typing.

### 20. Is an empty string the same as None?

No. An empty string (`""`) is a string object containing zero characters. `None` is a separate special value representing the absence of a value.

```python
empty_text = ""
missing_value = None

print(type(empty_text))     # <class 'str'>
print(type(missing_value))  # <class 'NoneType'>
print(empty_text is None)   # False
```

Both are falsy in a Boolean context, but they are not the same value or type.

---

## Practical Assignments

Complete these without copying the solution first.

### Assignment 1: Create and display variables

- Create variables for a person's name, age, height, and whether they are currently learning Python.
- Print each value.
- Print the type of each value using `type()`.

### Assignment 2: Identifier practice

- Create five valid variable names using `snake_case`.
- Write three invalid variable names as comments.
- Explain why each invalid name is not allowed.

### Assignment 3: Numeric data types

- Create one `int`, one `float`, and one `complex` variable.
- Print each variable's type.
- Display the real and imaginary parts of the complex number.

### Assignment 4: Type conversion

- Convert the string `"250"` into an integer.
- Convert the integer `45` into a float.
- Convert the number `99` into a string.
- Try converting `"Python"` into an integer and explain the error.

### Assignment 5: Mutable vs. immutable

- Create a list and modify one of its elements.
- Create a string and try to modify one of its characters.
- Observe the result and explain why the behavior differs.

### Assignment 6: Equality vs. identity

- Create two separate lists containing the same values.
- Compare them with `==` and `is`.
- Assign one list to a third variable and compare the references again.

---

## Quick Interview Revision

| Question | Key point |
|---|---|
| What is a variable? | A name that refers to an object |
| What does `=` do? | Assigns a value/object reference to a name |
| What is an identifier? | A name for a program element |
| What is a keyword? | A reserved word in Python |
| Is Python dynamically typed? | Yes; types are determined at runtime |
| Main numeric types | `int`, `float`, `complex` |
| What is `str`? | Immutable Unicode text sequence |
| What is `bool`? | Type with `True` and `False` |
| What is `None`? | Special value representing no value |
| How do you check a type? | `type()` or `isinstance()` |
| What is type conversion? | Converting a value from one type to another |
| Mutable example | `list`, `dict`, `set` |
| Immutable example | `int`, `float`, `str`, `tuple` |
| `==` vs. `is` | Value equality vs. object identity |

## Practice Checklist

- [ ] I can explain what a variable is.
- [ ] I can create variables with valid identifiers.
- [ ] I can identify common Python keywords.
- [ ] I understand dynamic typing.
- [ ] I can recognize `int`, `float`, and `complex`.
- [ ] I can recognize `str`, `bool`, and `NoneType`.
- [ ] I can use `type()` and `isinstance()`.
- [ ] I can perform explicit type conversion.
- [ ] I understand implicit type conversion.
- [ ] I can explain mutable and immutable objects.
- [ ] I can distinguish `==` from `is`.
- [ ] I have completed the practical assignments.

## Key Reminders

- Python is dynamically typed, but it still enforces type rules during operations.
- Variable names are case-sensitive.
- Use descriptive names and follow `snake_case` for ordinary variables.
- `None` is not the same as `0`, `False`, or an empty string.
- `int()` truncates a floating-point value toward zero; it does not round.
- Strings and numbers are immutable; lists, dictionaries, and sets are mutable.
- Use `==` for value comparison and `is` for identity checks.
- Practice predicting output before running code.

---

**Chapter 2 complete when:** you can explain each topic in your own words, run every practice file, solve the assignments independently, and answer the interview questions without memorizing them word for word.
