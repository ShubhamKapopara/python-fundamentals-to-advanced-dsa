# Chapter 4 - Operators
# File 1: Arithmetic operators

a = 10
b = 3

print("Addition:", a + b)             # 13
print("Subtraction:", a - b)          # 7
print("Multiplication:", a * b)       # 30
print("Division:", a / b)             # 3.333...
print("Floor division:", a // b)      # 3
print("Modulus:", a % b)              # 1
print("Exponentiation:", a ** b)      # 1000

# / always performs true division and returns a float.
# // rounds the quotient down toward negative infinity.
print(7 / 2)    # 3.5
print(7 // 2)   # 3
print(-7 // 2)  # -4

# Modulus gives the remainder.
print(17 % 5)   # 2

# Useful even/odd check.
number = 14
print("Is even:", number % 2 == 0)

# Augmented assignment is covered in the next practice file.
