# Chapter 3: Input and Output

## Learning Objectives

By the end of this chapter, you should be able to:

- Read keyboard input using `input()`.
- Explain why `input()` always returns a string.
- Convert input into integers and floating-point numbers.
- Handle invalid conversions with `try` and `except`.
- Display output using `print()`.
- Format values with f-strings and `format()`.
- Control decimal precision, alignment, and separators.
- Use common escape sequences and raw strings.
- Build small interactive programs.

## Practice Files

| File | Topic |
|---|---|
| `01_input_function.py` | Reading user input |
| `02_input_type_conversion.py` | Converting input and handling invalid values |
| `03_formatted_output.py` | f-strings, `format()`, precision, and alignment |
| `04_escape_sequences.py` | Escape sequences and raw strings |
| `05_input_output_practice.py` | Interactive input/output exercises |

## Questions and Answers

Try answering each question aloud before reviewing the explanation.

### 1. What are input and output in Python?

Input is information a program receives, commonly from a user. Output is information the program displays or produces. Python commonly uses `input()` for keyboard input and `print()` to display output.

```python
name = input("Enter your name: ")
print("Hello,", name)
```

### 2. What does `input()` do?

It displays an optional prompt, waits for the user to type a line and press Enter, then returns the entered text as a string.

### 3. What data type does `input()` return?

It always returns `str`, even when the user enters digits.

```python
age = input("Enter age: ")
print(type(age))  # <class 'str'>
```

Entering `25` gives the string `"25"`, not the integer `25`.

### 4. Why is type conversion needed after `input()`?

Because the returned value is a string. Convert it before performing numeric calculations.

```python
first = input("First number: ")
second = input("Second number: ")

print(first + second)  # "1020" if inputs are 10 and 20
total = int(first) + int(second)
print(total)           # 30
```

The first operation concatenates strings; the second adds integers.

### 5. What is the difference between `int()` and `float()`?

- `int()` converts a compatible value to an integer.
- `float()` converts a compatible value to a floating-point number.

```python
count = int("25")
price = float("19.99")
```

The string `"19.99"` cannot be directly converted using `int()`; that raises `ValueError`. Also, `int(19.99)` truncates the fractional part and gives `19`, rather than rounding.

### 6. What happens when conversion receives invalid text?

Python raises `ValueError` if the text is not a valid representation of the requested number.

```python
text = input("Enter a whole number: ")
try:
    number = int(text)
    print(number * 2)
except ValueError:
    print("Please enter a valid whole number.")
```

The `try` block contains code that may raise an exception. The matching `except` block handles it.

### 7. What is the difference between `print()` and `input()`?

| `print()` | `input()` |
|---|---|
| Displays output | Reads keyboard input |
| Does not wait for a user response | Waits for Enter |
| Returns `None` | Returns a string |

### 8. What do `sep` and `end` do in `print()`?

`sep` controls the separator between multiple values (default: one space). `end` controls what is printed after the values (default: newline, `\n`).

```python
print("Python", "Java", "C++", sep=" | ")
print("Hello", end=" ")
print("World")
```

Output:

```text
Python | Java | C++
Hello World
```

### 9. What is an f-string?

An f-string is a formatted string literal. Add `f` before the quote and place variables or expressions inside curly braces.

```python
name = "Alex"
age = 24
print(f"{name} is {age} years old.")
print(f"Next year: {age + 1}")
```

### 10. What is the difference between f-strings and `format()`?

Both insert values into strings. F-strings put expressions directly inside the string; `format()` uses replacement fields.

```python
name = "Alex"
age = 24
print(f"{name} is {age}.")
print("{} is {}.".format(name, age))
```

### 11. How do you control decimal places in output?

Use a format specification such as `:.2f` to display two digits after the decimal point.

```python
price = 12.5
print(f"Price: {price:.2f}")  # Price: 12.50
```

This changes the display, not the original variable's stored value.

### 12. How can you align text in an f-string?

Use `<` for left alignment, `>` for right alignment, and `^` for center alignment. The number specifies the minimum field width.

```python
word = "Python"
print(f"|{word:<10}|")
print(f"|{word:>10}|")
print(f"|{word:^10}|")
```

### 13. What are escape sequences?

Escape sequences begin with a backslash and represent special characters inside strings.

| Sequence | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Horizontal tab |
| `\\` | Backslash |
| `\'` | Single quote |
| `\"` | Double quote |

```python
print("First line\nSecond line")
print("Name:\tAlex")
```

### 14. What is a raw string?

A raw string begins with `r` or `R`. Backslashes are treated literally for most escape-sequence purposes, which is useful for paths and regular expressions.

```python
path = r"C:\Users\Alex\Documents"
print(path)
```

A raw string cannot end with an odd number of backslashes.

### 15. Does `print()` return a value?

Yes. Its return value is `None`; its purpose is to display output.

```python
result = print("Hello")
print(result)  # None
```

Use `return` in a function when you need to send a value back to its caller.

### 16. What is the difference between string concatenation and numeric addition?

The `+` operator joins strings but adds numeric values.

```python
print("10" + "20")  # 1020
print(10 + 20)      # 30
```

Convert input to the intended numeric type before arithmetic.

## Quick Interview Revision

| Question | Key point |
|---|---|
| What does `input()` return? | A string (`str`) |
| Why convert input? | To perform numeric operations |
| What does `int()` do? | Converts compatible values to integers |
| What does `float()` do? | Converts compatible values to floating-point numbers |
| Invalid numeric conversion? | Can raise `ValueError` |
| What does `print()` return? | `None` |
| What does `sep` control? | Separator between printed values |
| What does `end` control? | Text printed after values |
| What is an f-string? | A formatted string using `f` and curly braces |
| What does `:.2f` mean? | Display two digits after the decimal point |
| What does `\n` mean? | New line |
| What does `\t` mean? | Horizontal tab |
| What is a raw string? | A string treating backslashes literally for most escapes |
| What does `try/except` do? | Handles exceptions such as invalid conversions |
