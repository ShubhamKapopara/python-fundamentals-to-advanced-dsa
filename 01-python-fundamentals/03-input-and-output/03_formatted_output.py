# Chapter 3 - Input and Output
# File 3: Formatting output

name = "Taylor"
age = 25
score = 92.4567

# f-strings: put expressions inside curly braces.
print(f"My name is {name} and I am {age} years old.")

# Expressions can be evaluated inside an f-string.
print(f"Next year, I will be {age + 1}.")

# Control the number of digits after the decimal point.
print(f"Score: {score:.2f}")

# The format() method is another way to insert values.
print("Name: {}, Age: {}".format(name, age))

# You can use positional indexes with format().
print("{1} is {0} years old.".format(age, name))

# Alignment and width examples.
print(f"|{name:<10}|")  # Left aligned
print(f"|{name:>10}|")  # Right aligned
print(f"|{name:^10}|")  # Centered

# Thousands separator for large numbers.
population = 1234567
print(f"Population: {population:,}")
