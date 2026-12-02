# Chapter 3 - Input and Output
# File 1: Getting input from the user

# input() displays a prompt and waits for the user to type something.
# It always returns the entered value as a string.

name = input("Enter your name: ")
print("Hello,", name)

# You can store input in variables and use it later.
city = input("Enter your city: ")
print("You entered:", city)

# Try entering different values and observe that input() returns text,
# even when the entered characters look like a number.
value = input("Enter any value: ")
print("Value:", value)
print("Data type:", type(value))
