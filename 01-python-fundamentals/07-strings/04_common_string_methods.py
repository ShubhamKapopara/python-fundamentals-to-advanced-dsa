# Chapter 7: Strings in Python
# File 4: Common String Methods

text = "  learn Python programming  "

# Case conversion methods return new strings.
print(text.upper())
print(text.lower())
print("python programming".capitalize())
print("python programming".title())
print("PyThOn".swapcase())

# Remove whitespace from the ends.
print(text.strip())
print(text.lstrip())
print(text.rstrip())

# replace(old, new) returns a new string.
sentence = "I like Java"
print(sentence.replace("Java", "Python"))

# find() returns -1 when the text is not found.
print(sentence.find("like"))
print(sentence.find("Ruby"))

# index() raises ValueError if the text is not found.
print(sentence.index("Java"))
# print(sentence.index("Ruby"))  # ValueError

# count() counts non-overlapping occurrences.
print("banana".count("an"))

# Check the beginning and ending.
filename = "report.pdf"
print(filename.startswith("report"))
print(filename.endswith(".pdf"))

# Methods can be chained because they return strings.
raw_name = "  aLEX mORGAN  "
clean_name = raw_name.strip().title()
print(clean_name)
