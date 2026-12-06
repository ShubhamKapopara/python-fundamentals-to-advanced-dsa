# Chapter 7: Strings in Python
# File 1: String Creation and Basics

# Strings can use single quotes or double quotes.
single_quoted = 'Hello'
double_quoted = "Python"

# Triple quotes can create multi-line strings.
multi_line = """This is a
multi-line string."""

print(single_quoted)
print(double_quoted)
print(multi_line)

# An empty string contains zero characters.
empty_text = ""
print("Length:", len(empty_text))

# len() returns the number of characters.
language = "Python"
print("Language:", language)
print("Number of characters:", len(language))

# + joins strings together (concatenation).
first = "Hello"
second = "World"
message = first + ", " + second + "!"
print(message)

# * repeats a string.
print("ha" * 3)

# A string can contain digits, spaces, and symbols.
mixed_text = "Room 204 - A!"
print(mixed_text)
print("Length:", len(mixed_text))

# Remember: input() returns a string.
# Convert it when you need a numeric value.
# age = int(input("Enter your age: "))
