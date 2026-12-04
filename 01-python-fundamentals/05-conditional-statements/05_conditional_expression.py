# Syntax: value_if_true if condition else value_if_false

age = 19
status = "Adult" if age >= 18 else "Minor"
print(status)

number = 7
result = "Even" if number % 2 == 0 else "Odd"
print(result)

a = 15
b = 9
largest = a if a > b else b
print("Largest:", largest)

# Use a regular if/else for multi-step or complex logic.
score = 76
if score >= 50:
    message = "Pass"
else:
    message = "Fail"
print(message)

# Practice: positive/not positive, smaller of two numbers, weekday/weekend.
