# Chapter 7: Strings in Python
# File 5: String Validation Methods

# These methods return True or False.
print("Python".isalpha())       # True: letters only
print("2048".isdigit())         # True: digits only
print("Room204".isalnum())      # True: letters and digits
print("   ".isspace())          # True: whitespace only
print("python".islower())       # True: cased letters are lowercase
print("PYTHON".isupper())       # True: cased letters are uppercase
print("Hello World".istitle())  # True: title case

# A string containing spaces is not alphabetic.
print("Hello World".isalpha())  # False

# An empty string returns False for these validation methods.
print("".isalpha())  # False
print("".isdigit())  # False

# Validate user input before converting it.
age_text = "25"

if age_text.isdigit():
    age = int(age_text)
    print("Age:", age)
else:
    print("Please enter digits only.")

# isdigit() accepts some Unicode digit characters.
# For strict ASCII digits, use text.isascii() and text.isdecimal().
