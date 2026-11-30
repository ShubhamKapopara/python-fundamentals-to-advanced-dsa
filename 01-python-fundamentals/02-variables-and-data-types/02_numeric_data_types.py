# Chapter 2: Variables and Data Types
# File 2: int, float, and complex

# Integer: whole numbers
integer_number = 42
negative_number = -7
zero = 0

# Float: floating-point numbers
price = 19.99
temperature = -2.5

# Complex: real and imaginary parts
complex_number = 3 + 4j

print(integer_number, type(integer_number))
print(negative_number, type(negative_number))
print(zero, type(zero))
print(price, type(price))
print(temperature, type(temperature))
print(complex_number, type(complex_number))

# Access the real and imaginary parts of a complex number.
print("Real part:", complex_number.real)
print("Imaginary part:", complex_number.imag)

# An integer and a float can compare as equal.
print(10 == 10.0)  # True

# Arithmetic with int and float produces a float in this example.
result = 10 + 2.5
print(result, type(result))

# Floating-point values are approximate.
print(0.1 + 0.2)
