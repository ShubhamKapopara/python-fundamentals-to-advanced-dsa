# Chapter 7: Strings in Python
# File 3: Immutability and String Operations

word = "cat"

# Strings are immutable: individual characters cannot be reassigned.
# The following line raises TypeError:
# word[0] = "b"

# Create a new string instead.
word = "b" + word[1:]
print(word)  # bat

# Concatenation creates a combined string.
greeting = "Hello" + " " + "Python"
print(greeting)

# Repetition creates repeated text.
print("Python! " * 2)

# Membership checks whether text is present.
print("Py" in "Python")        # True
print("Java" not in "Python")  # True

# String comparisons are case-sensitive.
print("python" == "Python")  # False
print("apple" < "banana")    # True (lexicographic comparison)

# Traverse a string one character at a time.
for character in "Code":
    print(character)

# enumerate() provides each character's index and value.
for index, character in enumerate("Code"):
    print(index, character)

# A method returns a new string; it does not change the original.
text = "python"
upper_text = text.upper()
print(text)        # python
print(upper_text)  # PYTHON
