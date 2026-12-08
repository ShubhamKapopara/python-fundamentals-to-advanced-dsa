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

# Strings have the built-in data type str.
name = "Shubham"
city = "Chicago"
programming_language = "Python"

print("Name:", name)
print("City:", city)
print("Programming language:", programming_language)

print("Name type:", type(name))
print("City type:", type(city))
print("Programming language type:", type(programming_language))

# A string containing digits is still a string.
text_number = "12345"
integer_number = 12345

print("text_number:", text_number, "| Type:", type(text_number))
print("integer_number:", integer_number, "| Type:", type(integer_number))

# Practice: Create variables for your name, age, city, and favorite language.
# Print each value and its data type.
# Remember: input() returns a string.
# Convert it when you need a numeric value.
# age = int(input("Enter your age: "))
