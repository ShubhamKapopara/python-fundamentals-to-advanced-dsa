# Chapter 2: Variables and Data Types
# File 3: str, bool, and NoneType

# Strings can use single or double quotes.
single_quoted = 'Hello'
double_quoted = "Python"
multi_line = """This is
a multi-line string."""

print(single_quoted, type(single_quoted))
print(double_quoted, type(double_quoted))
print(multi_line, type(multi_line))

# Strings are immutable.
language = "Python"
# language[0] = "J"  # Uncommenting this line raises TypeError.
language = "J" + language[1:]  # Creates a new string.
print(language)

# Boolean values: True and False.
is_active = True
is_finished = False

print(is_active, type(is_active))
print(is_finished, type(is_finished))
print(10 > 5, type(10 > 5))

# None represents the absence of a value.
result = None

print(result)
print(type(result))
print(result is None)  # True

# None, False, zero, and an empty string are different values.
print(None == False)  # False
print(0 == False)     # True
print("" == None)     # False
