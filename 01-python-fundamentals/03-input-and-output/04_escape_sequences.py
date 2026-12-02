# Chapter 3 - Input and Output
# File 4: Escape sequences in strings

# An escape sequence begins with a backslash.
print("First line\nSecond line")       # New line
print("Name:\tAlex")                   # Horizontal tab
print("She said, \"Hello!\"")          # Double quote inside a string
print('It\'s Python.')                 # Single quote inside a string
print("Backslash: \\")                # A literal backslash

# Raw strings treat backslashes mostly as literal characters.
# They are useful for paths and regular-expression patterns.
path = r"C:\Users\Student\Documents"
print(path)

# Explore these common escape sequences:
# \n  New line
# \t  Horizontal tab
# \\  Backslash
# \"  Double quotation mark
# \'  Single quotation mark
