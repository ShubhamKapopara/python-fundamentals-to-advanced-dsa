# Chapter 3 - Input and Output
# File 5: Input and output practice

# Exercise 1: Ask for two numbers and display their sum.
first_text = input("Enter the first number: ")
second_text = input("Enter the second number: ")

try:
    first = float(first_text)
    second = float(second_text)
    print(f"The sum of {first} and {second} is {first + second}.")
except ValueError:
    print("Both inputs must be valid numbers.")

# Exercise 2: Ask for a name and favorite programming language.
name = input("Enter your name: ")
language = input("Enter your favorite programming language: ")
print(f"Hello, {name}! You like {language}.")

# Exercise 3: Convert a temperature from Celsius to Fahrenheit.
celsius_text = input("Enter temperature in Celsius: ")

try:
    celsius = float(celsius_text)
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:.1f}°C is {fahrenheit:.1f}°F.")
except ValueError:
    print("Please enter a valid temperature.")

# Practice independently:
# 1. Ask for a rectangle's length and width; display its area.
# 2. Ask for a birth year and estimate the person's age.
# 3. Ask for an item's price and quantity; display the total.
