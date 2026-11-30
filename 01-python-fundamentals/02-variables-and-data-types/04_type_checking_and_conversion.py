# Chapter 2: Variables and Data Types
# File 4: type(), isinstance(), and type conversion

# type() returns the exact type of an object.
age = 25
name = "Alex"
print(type(age))
print(type(name))

# isinstance() checks whether an object is an instance of a type.
print(isinstance(age, int))       # True
print(isinstance(name, str))      # True
print(isinstance(True, int))      # True: bool is a subclass of int.

# Explicit type conversion.
number_text = "250"
number = int(number_text)
print(number, type(number))

integer_value = 45
float_value = float(integer_value)
print(float_value, type(float_value))

score = 99
score_text = str(score)
print(score_text, type(score_text))

# Implicit conversion in a compatible numeric operation.
calculation = 10 + 2.5
print(calculation, type(calculation))

# Conversion errors:
# int("Python") raises ValueError.
# int("10.5") raises ValueError because this is not an integer literal.

# Convert a decimal string to float first, then to int.
decimal_text = "10.5"
converted = int(float(decimal_text))
print(converted)  # 10; int() truncates toward zero, it does not round.
