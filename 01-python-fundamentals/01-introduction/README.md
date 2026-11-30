# Chapter 1: Introduction to Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what Python is and where it is used.
- Identify the main features of Python.
- Understand how the Python interpreter executes a program.
- Run Python in interactive mode and script mode.
- Create and execute a `.py` file.
- Use single-line comments and documentation strings appropriately.
- Display output with the `print()` function.
- Use the `sep` and `end` parameters.
- Understand basic Python syntax, case sensitivity, and indentation.

## Topics

1. What is Python?
2. Features and common uses of Python
3. Python interpreter and execution
4. Running Python in interactive mode and script mode
5. Writing and running a `.py` file
6. Comments and docstrings
7. The `print()` function
8. The `sep` and `end` parameters
9. Basic syntax and indentation
10. Python case sensitivity

## Practice Files

| File | Topic |
|---|---|
| `01_hello_world.py` | First Python program |
| `02_comments.py` | Single-line comments and documentation strings |
| `03_print_function.py` | Printing text, numbers, and multiple values |

## Interview Questions and Answers

Use these questions to prepare for beginner-level Python interviews. Try explaining each answer in your own words before reviewing it.

### 1. What is Python?

Python is a high-level, general-purpose programming language known for its readable syntax and versatility. It is used in web development, automation, data analysis, artificial intelligence, machine learning, and software development.

### 2. What are the main features of Python?

- **Easy to learn:** Its syntax is readable and relatively simple.
- **High-level:** Developers do not need to manage low-level hardware details for most tasks.
- **Interpreted:** Python programs are commonly run through a Python interpreter.
- **Dynamically typed:** Variable types do not need to be declared explicitly.
- **Object-oriented:** Python supports classes, objects, inheritance, and polymorphism.
- **Cross-platform:** Python runs on operating systems such as Windows, macOS, and Linux.
- **Large ecosystem:** It has a large standard library and many third-party packages.
- **Open-source:** Python is freely available to use and distribute.

### 3. Where is Python used?

Common areas include:

- Data analytics and data science
- Artificial intelligence and machine learning
- Web development and API development
- Automation and scripting
- Scientific and numerical computing
- Cybersecurity
- General software development

Examples of popular libraries include Pandas, NumPy, Matplotlib, Scikit-learn, Django, and Flask.

### 4. What is the Python interpreter?

The Python interpreter is software that runs Python programs. In the standard CPython implementation, source code is generally compiled into bytecode, which is then executed by the Python virtual machine.

### 5. What is the difference between interactive mode and script mode?

**Interactive mode** lets you enter and execute statements one at a time. It is useful for testing small pieces of code.

**Script mode** runs code saved in a file, usually with a `.py` extension. It is useful for writing, saving, and maintaining complete programs.

Example interactive session:

```python
>>> 10 + 20
30
```

Example script file, `hello.py`:

```python
print("Hello, Python!")
```

Run it from a terminal with `python hello.py` or, on some systems, `python3 hello.py`.

### 6. What is a `.py` file?

A `.py` file is a Python source-code file containing Python statements and instructions. It can be executed using the Python interpreter.

### 7. What are comments in Python?

Comments explain code and are ignored during normal program execution. A single-line comment begins with `#`.

```python
# Display a welcome message
print("Welcome")
```

Python does not have a dedicated multi-line comment syntax. Multiple lines beginning with `#` are commonly used for longer comments.

Triple-quoted strings are often used as documentation strings (docstrings) for modules, classes, and functions. They are strings, not technically comments.

```python
"""
This module demonstrates a simple Python program.
"""
```

### 8. What is the `print()` function?

`print()` is a built-in Python function that displays values, usually in the terminal.

```python
print("Hello Python")
print(100)
print(10 + 20)
```

Output:

```text
Hello Python
100
30
```

### 9. What are the `sep` and `end` parameters in `print()`?

- `sep` specifies the separator between multiple values. Its default value is a space.
- `end` specifies what is printed after the values. Its default value is a newline character (`\\n`).

Example using `sep`:

```python
print("Python", "Java", "C++", sep="-")
```

Output: `Python-Java-C++`

Example using `end`:

```python
print("Hello", end=" ")
print("World")
```

Output: `Hello World`

### 10. What is indentation in Python?

Indentation means the spaces at the beginning of a line. Python uses indentation to define code blocks, such as the body of an `if` statement, loop, or function. The standard convention is four spaces per indentation level.

```python
if 10 > 5:
    print("10 is greater than 5")
```

Incorrect indentation can cause an `IndentationError`. Mixing tabs and spaces inconsistently can cause a `TabError`.

### 11. Is Python case-sensitive?

Yes. Python treats uppercase and lowercase letters as different characters in identifiers. For example, `name` and `Name` are two different variables.

```python
name = "Alex"
Name = "Jordan"

print(name)
print(Name)
```

### 12. Is Python a compiled or interpreted language?

Python is commonly described as an interpreted language. More precisely, in CPython, source code is generally compiled into bytecode before the Python virtual machine executes it. Other Python implementations may work differently.

### 13. What happens if indentation is incorrect?

Python raises an error when required indentation is missing or inconsistent. For example, the following code raises an `IndentationError`:

```python
if True:
print("Hello")
```

The statement inside the `if` block must be indented.

### 14. What is the difference between `print()` and `return`?

`print()` displays information to the screen. The `return` statement sends a value back from a function to the code that called it.

```python
def show_sum(a, b):
    print(a + b)

def get_sum(a, b):
    return a + b

result = get_sum(10, 20)
print(result)
```

The value returned by `get_sum()` can be stored and reused. Printing a value does not automatically return it from a function.

## Quick Interview Revision

| Question | Key point |
|---|---|
| What is Python? | A high-level, general-purpose programming language |
| What is an interpreter? | Software that runs Python programs |
| What is a `.py` file? | A Python source-code file |
| Interactive mode | Executes statements one at a time |
| Script mode | Executes code saved in a file |
| What is a comment? | An explanation ignored during normal execution |
| What does `print()` do? | Displays output |
| What does `sep` do? | Separates values printed by one call |
| What does `end` do? | Controls what is printed at the end |
| What is indentation? | Defines Python code blocks |
| Is Python case-sensitive? | Yes |
| Is Python compiled or interpreted? | Commonly called interpreted; CPython compiles to bytecode |

## Practice Checklist

- [ ] Explain what Python is in your own words.
- [ ] Name at least five features of Python.
- [ ] Give examples of areas where Python is used.
- [ ] Explain the basic role of the Python interpreter.
- [ ] Describe the difference between interactive mode and script mode.
- [ ] Run a Python file from your editor or terminal.
- [ ] Write and run a Hello, World! program.
- [ ] Add comments to a program.
- [ ] Explain the difference between comments and docstrings.
- [ ] Use `print()` with strings, numbers, and multiple values.
- [ ] Experiment with the `sep` and `end` parameters.
- [ ] Demonstrate correct indentation.
- [ ] Explain Python case sensitivity.
- [ ] Answer the interview questions without copying the answers.

## Practical Assignments

Complete these exercises yourself and add your solutions to this chapter:

1. Write a program that prints `Hello, World!`.
2. Write a program containing three comments explaining what the program does.
3. Print a name, an age, and a favorite programming language using `print()`.
4. Print three programming languages separated by ` | ` using `sep`.
5. Print two sentences on the same line using `end`.
6. Write an `if` statement that demonstrates correct indentation.
7. Create a program demonstrating Python's case sensitivity.

## Key Reminders

- Python executes statements in order unless control-flow statements change that order.
- Indentation is part of Python syntax, not just a formatting preference.
- The default `sep` value in `print()` is a space.
- The default `end` value in `print()` is a newline.
- Comments and docstrings serve different purposes.

Complete the examples and practical assignments yourself. Make sure you can explain the interview questions in your own words before moving to Chapter 2.
