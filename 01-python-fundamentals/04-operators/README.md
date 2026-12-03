# Chapter 4: Operators in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what operators and operands are.
- Use arithmetic operators for mathematical calculations.
- Compare values using comparison operators.
- Update variables using assignment and augmented assignment operators.
- Combine conditions using logical operators.
- Understand short-circuit evaluation and truthy/falsy values.
- Perform bitwise operations on integers.
- Check collection membership using `in` and `not in`.
- Compare object identity using `is` and `is not`.
- Apply operator precedence and associativity correctly.
- Write expressions that are readable and easy to maintain.

## Practice Files

| File | Topic |
|---|---|
| `01_arithmetic_operators.py` | Arithmetic operators |
| `02_comparison_operators.py` | Comparison operators |
| `03_assignment_operators.py` | Assignment and augmented assignment |
| `04_logical_operators.py` | Logical operators and short-circuit evaluation |
| `05_bitwise_operators.py` | Bitwise operators |
| `06_membership_and_identity_operators.py` | Membership and identity operators |
| `07_operator_precedence.py` | Operator precedence and associativity |
| `08_operators_practice.py` | Combined operator exercises |

## Questions and Answers

Try answering each question aloud before reviewing the explanation.

### 1. What is an operator in Python?

An operator is a symbol or keyword that performs an operation on one or more values. The values on which an operator works are called operands.

```python
result = 10 + 5
```

Here, `+` is the operator, and `10` and `5` are operands.

### 2. What are the main categories of Python operators?

Python includes these commonly used categories:

- Arithmetic
- Comparison (relational)
- Assignment
- Logical
- Bitwise
- Membership
- Identity

### 3. What are arithmetic operators?

Arithmetic operators perform mathematical calculations.

| Operator | Meaning | Example | Result |
|---|---|---:|---:|
| `+` | Addition | `10 + 3` | `13` |
| `-` | Subtraction | `10 - 3` | `7` |
| `*` | Multiplication | `10 * 3` | `30` |
| `/` | True division | `10 / 3` | `3.333...` |
| `//` | Floor division | `10 // 3` | `3` |
| `%` | Modulus (remainder) | `10 % 3` | `1` |
| `**` | Exponentiation | `2 ** 3` | `8` |

### 4. What is the difference between division and floor division?

The `/` operator performs true division and returns a floating-point result. The `//` operator performs floor division, rounding the quotient down toward negative infinity.

```python
print(7 / 2)    # 3.5
print(7 // 2)   # 3
print(-7 // 2)  # -4
```

Notice that `-7 // 2` is `-4`, not `-3`, because floor division rounds down.

### 5. What is the modulus operator?

The modulus operator `%` returns the remainder after division. It is often used to check divisibility or determine whether an integer is even or odd.

```python
print(17 % 5)       # 2
print(12 % 3 == 0)  # True
print(7 % 2)        # 1: odd
```

### 6. What are comparison operators?

Comparison operators compare two values and produce a Boolean result (`True` or `False`).

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Example:

```python
age = 20
print(age >= 18)  # True
```

### 7. What is the difference between `=` and `==`?

- `=` is the assignment operator. It assigns a value to a variable.
- `==` is the equality comparison operator. It checks whether two values are equal.

```python
number = 10
print(number == 10)  # True
```

### 8. What are assignment and augmented assignment operators?

The assignment operator `=` binds a value to a variable. Augmented assignment operators perform an operation and assign the result back to the variable.

| Operator | Equivalent idea |
|---|---|
| `+=` | `x = x + value` |
| `-=` | `x = x - value` |
| `*=` | `x = x * value` |
| `/=` | `x = x / value` |
| `//=` | `x = x // value` |
| `%=` | `x = x % value` |
| `**=` | `x = x ** value` |

```python
score = 10
score += 5
print(score)  # 15
```

### 9. What are logical operators?

Logical operators combine or reverse conditions.

- `and`: the result is truthy only if both operands are truthy.
- `or`: the result is truthy if at least one operand is truthy.
- `not`: reverses the truth value of its operand.

```python
age = 22
has_id = True

print(age >= 18 and has_id)  # True
print(age < 18 or has_id)    # True
print(not has_id)            # False
```

### 10. What is short-circuit evaluation?

Python may skip evaluating the second operand of `and` or `or` when the first operand already determines the result.

- For `and`, if the first operand is falsy, Python does not evaluate the second.
- For `or`, if the first operand is truthy, Python does not evaluate the second.

```python
def check():
    print("Function called")
    return True

print(False and check())  # check() is skipped
print(True or check())    # check() is skipped
```

Short-circuiting is useful for efficient conditions and safe guard checks.

### 11. Do logical operators always return Boolean values?

No. In Python, `and` and `or` return one of their operands, not necessarily a Boolean. `not` always returns a Boolean.

```python
print("" or "Guest")       # Guest
print("Python" and 100)    # 100
print(not "Python")        # False
```

### 12. What are bitwise operators?

Bitwise operators perform operations on the binary representation of integers.

| Operator | Meaning |
|---|---|
| `&` | Bitwise AND |
| `|` | Bitwise OR |
| `^` | Bitwise XOR |
| `~` | Bitwise NOT |
| `<<` | Left shift |
| `>>` | Right shift |

For example, `5` is `0101` and `3` is `0011` in binary:

```python
print(5 & 3)  # 1: 0001
print(5 | 3)  # 7: 0111
print(5 ^ 3)  # 6: 0110
print(5 << 1) # 10
print(5 >> 1) # 2
print(~5)     # -6
```

### 13. What is the difference between logical and bitwise operators?

Logical operators (`and`, `or`, `not`) work with truth values and short-circuit. Bitwise operators (`&`, `|`, `~`, `^`) operate on individual bits of integer values.

Do not substitute one group for the other. Their behavior and precedence are different.

### 14. What are membership operators?

The membership operators `in` and `not in` test whether a value is present in a collection or sequence.

```python
languages = ["Python", "Java"]
print("Python" in languages)      # True
print("C++" not in languages)     # True
```

For dictionaries, membership checks keys by default, not values.

```python
person = {"name": "Alex", "age": 25}
print("name" in person)           # True
print("Alex" in person)           # False
print("Alex" in person.values())  # True
```

### 15. What are identity operators?

The identity operators `is` and `is not` check whether two references point to the same object in memory. They do not test whether two objects merely contain equal values.

```python
a = [1, 2]
b = [1, 2]
c = a

print(a == b)  # True: equal contents
print(a is b)  # False: different objects
print(a is c)  # True: same object
```

### 16. What is the difference between `==` and `is`?

- `==` checks value equality.
- `is` checks object identity.

Use `==` for normal value comparisons. Use `is` when identity matters, especially when checking whether a value is `None`.

```python
result = None
print(result is None)  # True
```

### 17. What is operator precedence?

Operator precedence determines which operation is evaluated first when an expression contains multiple operators.

```python
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20
```

Parentheses have higher precedence and can make the intended order clear. When unsure, use parentheses rather than relying on memory.

### 18. What is associativity?

Associativity determines the grouping direction when operators have the same precedence.

Most arithmetic operators group from left to right:

```python
print(20 / 5 * 2)  # 8.0
```

Exponentiation groups from right to left:

```python
print(2 ** 3 ** 2)  # 512, same as 2 ** (3 ** 2)
```

### 19. What is the result of `-2 ** 2` and why?

The result is `-4`. Exponentiation has higher precedence than unary minus, so Python evaluates it as `-(2 ** 2)`.

```python
print(-2 ** 2)    # -4
print((-2) ** 2)  # 4
```

### 20. How can you swap two variables in Python?

Python supports multiple assignment, so two variables can be swapped without a temporary variable.

```python
a = 10
b = 20
a, b = b, a
print(a, b)  # 20 10
```

## Quick Interview Revision

| Question | Key point |
|---|---|
| What is an operator? | A symbol or keyword that performs an operation |
| What does `/` do? | True division |
| What does `//` do? | Floor division |
| What does `%` return? | Remainder |
| What does `**` do? | Exponentiation |
| What do comparison operators return? | Boolean values |
| Difference between `=` and `==`? | Assignment vs. equality comparison |
| What does `+=` do? | Adds and assigns the result |
| What are logical operators? | `and`, `or`, and `not` |
| What is short-circuiting? | Skipping an unnecessary operand evaluation |
| What do bitwise operators work on? | Binary bits of integers |
| What does `in` check? | Membership in a collection |
| What does `is` check? | Object identity |
| Difference between `==` and `is`? | Value equality vs. object identity |
| What is precedence? | Determines which operator is evaluated first |
| What is associativity? | Determines grouping direction at the same precedence |
