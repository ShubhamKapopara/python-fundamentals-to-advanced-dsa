# Python evaluates objects by their truth value in conditions.
# Common falsy values: False, None, 0, 0.0, 0j, empty strings and collections.

items = []
if items:
    print("The list contains items.")
else:
    print("The list is empty.")

name = ""
if name:
    print("A name was provided.")
else:
    print("The name is empty.")

print(bool(0))
print(bool(10))
print(bool(""))
print(bool("Python"))
print(bool([]))
print(bool([1, 2]))
print(bool(None))

# If zero is valid and only None should be rejected, use an identity check.
quantity = 0
if quantity is not None:
    print("Quantity was provided:", quantity)

# Practice: check non-empty names, shopping carts, and distinguish 0 from None.
