# Chapter 3 - Input and Output
# File 2: Converting user input into other data types

# input() always returns a string. Convert it before numeric calculations.

age_text = input("Enter your age: ")
age = int(age_text)
print("Next year, you will be", age + 1)

price_text = input("Enter the price: ")
price = float(price_text)
print("Price:", price)

# int() converts a valid integer string, such as "25".
# float() converts a valid decimal or integer string, such as "25.5" or "25".
# Invalid text raises ValueError.

# Safer conversion: handle invalid input.
number_text = input("Enter a whole number: ")

try:
    number = int(number_text)
    print("Twice the number is:", number * 2)
except ValueError:
    print("Please enter a valid whole number.")

# Try values such as 12, 12.5, and hello to compare the results.
