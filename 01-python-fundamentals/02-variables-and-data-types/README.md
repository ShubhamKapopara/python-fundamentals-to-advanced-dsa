# Chapter 2: Variables and Data Types

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what a variable is and how assignment works in Python.
- Create variables using valid identifiers and follow naming conventions.
- Recognize Python keywords and distinguish them from identifiers.
- Understand dynamic typing.
- Identify the built-in data types: `int`, `float`, `complex`, `str`, `bool`, and `NoneType`.
- Check an object's type using `type()`.
- Convert values between compatible data types.
- Explain mutable and immutable objects.
- Understand the difference between equality (`==`) and identity (`is`).

## Practice Files

| File | Topic |
|---|---|
| `01_variables_and_identifiers.py` | Variables, assignment, identifiers, and naming rules |
| `02_numeric_data_types.py` | Integers, floating-point numbers, and complex numbers |
| `03_string_boolean_none.py` | Strings, booleans, and the `None` value |
| `04_type_checking_and_conversion.py` | Type checking and type conversion |
| `05_mutability_and_identity.py` | Mutable vs. immutable objects, equality, and identity |

## Questions and Answers

Use these questions to prepare for beginner-level Python interviews. Try explaining each answer in your own words before reviewing it.

### 1. What is a variable in Python?

A variable is a name that refers to an object. You assign an object to a name using the assignment operator (`=`).

```python
age = 25
language = "Python"

print(age)
print(language)
```

Here, `age` refers to an integer object and `language` refers to a string object.

### 2. What are identifiers in Python?

An identifier is a name used for a variable, function, class, or another program element.

Rules for identifiers:

- They can contain letters, digits, and underscores.
- They cannot begin with a digit.
- They cannot contain spaces.
- They cannot be a Python keyword.
- They are case-sensitive.

Valid examples:

```python
student_name = "Alex"
age2 = 21
_total = 100
```

Invalid examples:

```python
# 2age = 21          # Cannot start with a digit
# student name = "A" # Cannot contain a space
# class = "Python"   # 'class' is a keyword
```

### 3. What are Python keywords?

Keywords are reserved words with predefined meanings in Python syntax. They cannot be used as ordinary identifiers.

Examples include `if`, `else`, `for`, `while`, `def`, `class`, `return`, `True`, `False`, and `None`.

You can inspect the keyword list using Python's `keyword` module:

```python
import keyword

print(keyword.kwlist)
print(keyword.iskeyword("for"))   # True
print(keyword.iskeyword("score")) # False
```

### 4. What is dynamic typing in Python?

Python is dynamically typed. You do not declare a variable's type in advance. A variable name can be reassigned to refer to an object of another type.

```python
value = 100
print(type(value))  # <class 'int'>

value = "Hello"
print(type(value))  # <class 'str'>
```

Python still enforces type rules when operations are performed. For example, adding a string and an integer directly raises a `TypeError`.

### 5. What are the main numeric data types in Python?

Python has three commonly used built-in numeric types:

- **`int`:** Whole numbers, such as `10`, `-5`, and `0`.
- **`float`:** Floating-point numbers, such as `3.14` and `-0.5`.
- **`complex`:** Numbers with real and imaginary parts, such as `2 + 3j`. Python uses `j` for the imaginary unit.

```python
whole_number = 42
decimal_number = 3.14
complex_number = 2 + 3j

print(type(whole_number))
print(type(decimal_number))
print(type(complex_number))
```

### 6. What is a string in Python?

A string (`str`) is an immutable sequence of Unicode characters. Strings can be written using single quotes, double quotes, or triple quotes.

```python
first = 'Hello'
second = "Python"
message = """This is
a multi-line string."""

print(first)
print(second)
print(message)
```

### 7. What is the Boolean data type?

The Boolean type (`bool`) has exactly two values: `True` and `False`. Capitalization matters.

```python
is_active = True
is_complete = False

print(type(is_active))
print(10 > 5)  # True
print(10 < 5)  # False
```

Boolean values are commonly produced by comparison and logical operations.

### 8. What is None in Python?

`None` is a special value that represents the absence of a value. Its type is called `NoneType`.

```python
result = None

print(result)
print(type(result))       # <class 'NoneType'>
print(result is None)     # True
```

Use `is None` to check whether a value is `None`. It is different from `0`, `False`, and an empty string.

### 9. How do you check the data type of a value?

Use the built-in `type()` function to inspect an object's type.

```python
number = 10
text = "Hello"
status = True

print(type(number))
print(type(text))
print(type(status))
```

You can also use `isinstance()` to check whether an object belongs to a type or one of its subclasses.

```python
print(isinstance(10, int))       # True
print(isinstance("Hello", str))  # True
```

### 10. What is type conversion in Python?

Type conversion means changing a value from one data type to another.

**Explicit conversion** is performed by the programmer using functions such as `int()`, `float()`, `str()`, `bool()`, and `complex()`.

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

**Implicit conversion** can happen automatically in compatible operations. For example:

```python
result = 10 + 2.5
print(result)        # 12.5
print(type(result))  # <class 'float'>
```

Not every conversion is possible. For example, `int("hello")` raises a `ValueError`.

### 11. What is the difference between mutable and immutable objects?

A mutable object can be changed after it is created. An immutable object cannot be changed after it is created.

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

word = "J" + word[1:]  # Creates a new string
print(word)            # Jython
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

### 13. What is the difference between type() and isinstance()?

`type(value)` returns the exact type of an object. `isinstance(value, SomeType)` checks whether the object is an instance of that type or a subclass.

```python
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()

print(type(dog) is Animal)      # False
print(isinstance(dog, Animal))  # True
```

### 14. What happens when you convert "10.5" directly to int?

`int("10.5")` raises a `ValueError` because the string is not a valid integer literal.

Convert it to a float first if that is the intended operation:

```python
value = int(float("10.5"))
print(value)  # 10
```

Converting a float to an integer truncates the fractional part toward zero; it does not round to the nearest integer.

### 15. Is an empty string the same as None?

No. An empty string (`""`) is a string containing zero characters. `None` is a separate special value representing the absence of a value.

```python
empty_text = ""
missing_value = None

print(type(empty_text))     # <class 'str'>
print(type(missing_value))  # <class 'NoneType'>
print(empty_text is None)   # False
```

Both are falsy in a Boolean context, but they are not the same value or type.

## Quick Interview Revision

| Question | Key point |
|---|---|
| What is a variable? | A name that refers to an object |
| What is an identifier? | A name for a program element |
| What is a keyword? | A reserved word in Python |
| Is Python dynamically typed? | Yes; types are determined at runtime |
| Main numeric types | `int`, `float`, `complex` |
| What is `str`? | Immutable Unicode text sequence |
| What is `bool`? | Type with `True` and `False` |
| What is `None`? | Special value representing no value |
| How do you check a type? | `type()` or `isinstance()` |
| What is type conversion? | Converting a value from one type to another |
| Mutable examples | `list`, `dict`, `set` |
| Immutable examples | `int`, `float`, `str`, `tuple` |
| `==` vs. `is` | Value equality vs. object identity |
