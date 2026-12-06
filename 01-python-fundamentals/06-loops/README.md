# Chapter 6: Loops in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain why loops are used in programming.
- Use `for` loops to iterate over sequences and other iterables.
- Use `while` loops when repetition depends on a condition.
- Generate sequences using `range()`.
- Control loop execution using `break`, `continue`, and `pass`.
- Use nested loops to solve problems involving multiple iterations.
- Understand the `else` clause in loops.
- Trace loop execution and avoid common infinite-loop mistakes.
- Analyze the basic time and space complexity of simple loops.

## Practice Files

| File | Concepts Covered |
|---|---|
| `01_for_loop.py` | Iteration, iterable objects, loop variable, strings and lists |
| `02_range_function.py` | `range(stop)`, `range(start, stop)`, `range(start, stop, step)`, reverse ranges |
| `03_while_loop.py` | Condition-controlled repetition, updating counters, input loops |
| `04_nested_loops.py` | Nested iteration, row and column logic, multiplication tables |
| `05_loop_control_statements.py` | `break`, `continue`, and `pass` |
| `06_loop_else_clause.py` | `else` with `for` and `while`, normal completion vs. break |
| `07_loop_patterns.py` | Number patterns, star patterns, and nested-loop practice |
| `08_loops_practice.py` | Combined exercises and basic complexity analysis |

## Questions and Answers

### 1. What is a loop in Python?

A loop repeatedly executes a block of code. Loops help avoid writing the same statements multiple times.

### 2. What types of loops does Python provide?

Python provides two main loop statements: `for` and `while`.

### 3. What is a `for` loop?

A `for` loop iterates over the items of an iterable, such as a string, list, tuple, set, dictionary, or range.

```python
for number in [1, 2, 3]:
    print(number)
```

### 4. What is a `while` loop?

A `while` loop repeatedly executes its body as long as its condition evaluates to `True`.

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

### 5. What is the difference between `for` and `while`?

- Use `for` when iterating over an iterable or a known sequence of values.
- Use `while` when repetition should continue until a condition changes.

Both can solve many of the same problems.

### 6. What does `range()` do?

`range()` produces an immutable sequence of integers, commonly used for looping a specific number of times.

- `range(stop)`: starts at 0 and stops before `stop`.
- `range(start, stop)`: starts at `start` and stops before `stop`.
- `range(start, stop, step)`: moves by `step` each time.

### 7. Is the stop value included in `range()`?

No. The stop value is excluded.

```python
for number in range(1, 5):
    print(number)  # 1, 2, 3, 4
```

### 8. How can you loop backwards using `range()`?

Use a negative step.

```python
for number in range(5, 0, -1):
    print(number)  # 5, 4, 3, 2, 1
```

### 9. What is an infinite loop?

An infinite loop is a loop that does not reach a stopping condition. It can happen when a `while` condition remains true because the variables controlling it are not updated correctly.

### 10. What does `break` do?

`break` immediately terminates the nearest enclosing loop. Execution continues with the first statement after that loop.

### 11. What does `continue` do?

`continue` skips the remaining statements in the current iteration and moves to the next iteration.

### 12. What does `pass` do?

`pass` is a placeholder statement. It performs no operation and allows a syntactically required block to remain empty.

### 13. What is a nested loop?

A nested loop is a loop inside another loop. For each iteration of the outer loop, the inner loop runs through its iterations.

### 14. How many times does a nested loop execute?

If the outer loop runs (n) times and the inner loop runs (m) times for every outer iteration, the inner body executes (n \times m) times. If both run (n) times, the total is (n^2).

### 15. Can a loop have an `else` clause?

Yes. Python allows `else` with both `for` and `while`. The `else` block runs when the loop finishes normally, including when a `while` condition becomes false or a `for` iterable is exhausted. It does not run if that loop exits through `break`.

### 16. What is the difference between `break` and `continue`?

- `break` exits the loop completely.
- `continue` skips only the current iteration.

### 17. Can we use `break` outside a loop?

No. Using `break` outside a loop or a `switch`-like construct is a syntax error in Python.

### 18. What is the time complexity of a simple loop?

If a loop performs a constant amount of work for each of (n) items, its time complexity is generally (O(n)).

### 19. What is the time complexity of two nested loops?

If both loops each run (n) times and the body takes constant time, the total time complexity is (O(n^2)).

### 20. What is the space complexity of a loop?

A loop that uses only a fixed number of extra variables generally has (O(1)) auxiliary space. If it creates a list containing (n) items, the additional space is generally (O(n)).

### 21. Does a loop always have (O(n)) time complexity?

No. Complexity depends on how many times the loop runs and the work performed in each iteration. A loop that repeatedly halves a value can take (O(\log n)); nested loops may take (O(n^2)) or another complexity.

### 22. What is an iterable?

An iterable is an object that can return its items one at a time, such as a list, tuple, string, set, dictionary, or range.

### 23. What is the difference between an iterable and an iterator?

An iterable can provide an iterator. An iterator produces the next item when requested and keeps track of its iteration state. The built-in functions `iter()` and `next()` are used to work with iterators.

### 24. How do you avoid an accidental infinite `while` loop?

Make sure the loop condition can eventually become false. Update the variables involved in the condition, and test boundary conditions carefully.

## Quick Interview Revision

- **`for`:** Iterates over items from an iterable.
- **`while`:** Repeats while a condition is true.
- **`range()`:** Generates an integer sequence; its stop value is exclusive.
- **`break`:** Exits the nearest loop.
- **`continue`:** Skips to the next iteration.
- **`pass`:** Does nothing; used as a placeholder.
- **Nested loop:** A loop inside another loop.
- **Loop `else`:** Runs after normal loop completion, but not after that loop exits with `break`.
- **Single loop over (n) items:** Usually (O(n)) time.
- **Two full nested loops over (n) items:** Usually (O(n^2)) time.
- **Fixed extra variables:** Usually (O(1)) auxiliary space.
- **Building a collection of (n) items:** Usually (O(n)) auxiliary space.
- **Complexity depends on:** Iteration count, work per iteration, and extra memory used.
