# Chapter 5: Conditional Statements in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain why conditional statements are used in Python.
- Write conditions using if, elif, and else.
- Understand how Python evaluates conditions.
- Use nested conditional statements.
- Understand truthy and falsy values.
- Combine conditions using logical operators.
- Write conditional (ternary) expressions.
- Use match-case to match values and patterns.
- Choose an appropriate conditional structure for a problem.
- Solve beginner-level decision-making problems.

## Practice Files

| File | Description |
|---|---|
| 01_if_statement.py | The if statement, conditions, and indentation |
| 02_if_else_elif.py | if, elif, else, and multiple decision branches |
| 03_nested_conditions.py | Nested if statements and simplifying conditions |
| 04_truthy_falsy_conditions.py | Truthy and falsy values in conditions |
| 05_conditional_expression.py | Conditional (ternary) expressions |
| 06_match_case.py | Pattern matching with match-case (Python 3.10+) |
| 07_conditional_statements_practice.py | Combined conditional statement exercises |

## Questions and Answers

### 1. What are conditional statements in Python?

Conditional statements control the flow of a program by allowing it to make decisions. A block of code runs only when its condition is satisfied.

### 2. What is an if statement?

An if statement executes its indented block when its condition evaluates to True. If the condition is False, Python skips that block.

### 3. What is the difference between if, elif, and else?

- if checks the first condition.
- elif checks another condition if previous conditions were false.
- else runs when none of the preceding conditions were true.

### 4. Can an if statement have multiple elif blocks?

Yes. You can use multiple elif blocks to check several alternatives. At most one branch in a single if/elif/else chain executes: the first branch whose condition is true.

### 5. What happens if multiple independent if statements are used?

Each independent if statement is evaluated separately. More than one block can execute if multiple conditions are true.

### 6. What is a nested if statement?

A nested if statement is an if statement placed inside another conditional block. It is useful when a decision depends on an earlier decision.

### 7. What is indentation's role in conditional statements?

Indentation defines the block of code controlled by a condition. Python requires consistent indentation, conventionally four spaces per level. Incorrect indentation can cause an IndentationError or change the program's logic.

### 8. What values are considered falsy in Python?

Common falsy values include False, None, numeric zero (0, 0.0, and 0j), empty strings, and empty collections such as [], (), {}, and set(). Most other values are truthy.

### 9. What is the difference between truthy and falsy values?

A truthy value behaves like True when used as a condition. A falsy value behaves like False. Python evaluates objects by their truth value, so a condition does not have to explicitly compare a value with True or False.

### 10. How do logical operators work in conditions?

- and: true when both operands are truthy.
- or: true when at least one operand is truthy.
- not: reverses the truth value.

Example:

    age = 25
    has_id = True

    if age >= 18 and has_id:
        print("Access allowed")

### 11. What is a conditional expression in Python?

A conditional expression selects one of two values based on a condition. It is also commonly called a ternary expression.

Syntax: value_if_true if condition else value_if_false

Example:

    age = 20
    status = "Adult" if age >= 18 else "Minor"

### 12. What is the difference between a conditional expression and an if-else statement?

A conditional expression produces a value and is useful for a short, simple choice. An if-else statement controls execution of one or more statements and is generally clearer for complex logic.

### 13. What is match-case in Python?

match-case is a structural pattern-matching statement introduced in Python 3.10. It compares a subject against patterns and executes the first matching case.

### 14. What does case underscore mean?

The underscore pattern is a wildcard. It matches any value not matched by earlier cases, so it is commonly used as the default case.

### 15. What does case 1 | 2 mean?

The vertical bar combines alternative patterns. This case matches either the value 1 or the value 2.

### 16. When should you use match-case instead of if-elif-else?

Use match-case when matching a value against several specific values or structural patterns. Use if-elif-else when checking ranges, comparisons, or complex Boolean conditions. Choose the structure that makes the logic easiest to understand.

### 17. What is the difference between nested conditions and logical operators?

Nested conditions put one decision inside another. Logical operators combine multiple conditions into one expression. For simple checks, combining conditions can reduce nesting; for multi-step decisions, nested conditions may be clearer.

### 18. How do you check whether a variable is not None?

Use the identity comparison:

    if value is not None:
        print("A value was provided")

This is more precise than checking if value is truthy when values such as 0, False, or an empty string are valid inputs.

### 19. What is a common mistake when writing an if-elif chain?

A common mistake is placing a broad condition before a more specific condition. Since Python executes only the first matching branch, later conditions may never be reached. Arrange conditions carefully, often from the most specific or highest threshold to the broadest.

### 20. Can conditional statements be used without an else block?

Yes. An if statement can be used by itself, and an if-elif chain does not require an else. If no condition is true and there is no else, Python simply continues after the conditional statement.

## Quick Interview Revision

| Concept | Key Point |
|---|---|
| if | Executes a block when a condition is true |
| elif | Checks another condition when earlier ones are false |
| else | Handles the case when no preceding condition is true |
| Nested if | A conditional statement inside another conditional block |
| Independent if | Each condition is evaluated separately |
| Truthy value | Behaves like true in a condition |
| Falsy value | Behaves like false in a condition |
| and | True when both operands are truthy |
| or | True when at least one operand is truthy |
| not | Reverses a truth value |
| Conditional expression | value1 if condition else value2 |
| match-case | Pattern matching, available from Python 3.10 |
| case _ | Wildcard/default pattern |
| is not None | Checks that a value is not the None object |
| Indentation | Defines the body of a conditional block |
