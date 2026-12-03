# Chapter 4 - Operators
# File 6: Membership and identity operators

# Membership: in and not in
languages = ["Python", "Java", "JavaScript"]

print("Python" in languages)       # True
print("C++" not in languages)      # True

message = "Learn Python step by step"
print("Python" in message)         # True
print("python" in message)         # False: string matching is case-sensitive

# For dictionaries, membership checks keys by default.
person = {"name": "Alex", "age": 25}
print("name" in person)            # True
print("Alex" in person)            # False: not a key
print("Alex" in person.values())   # True

# Identity: is and is not check whether two references
# point to the same object. They do not compare value equality.
first = [1, 2, 3]
second = [1, 2, 3]
third = first

print(first == second)  # True: same contents
print(first is second)  # False: different list objects
print(first is third)   # True: same object

# Use '==' for value comparison in normal cases.
# Use 'is' when checking identity, especially against None.
result = None
print(result is None)   # True
