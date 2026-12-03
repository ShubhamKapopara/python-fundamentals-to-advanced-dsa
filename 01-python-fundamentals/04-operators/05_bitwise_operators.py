# Chapter 4 - Operators
# File 5: Bitwise operators (integer operands)

a = 5   # Binary: 0101
b = 3   # Binary: 0011

print("AND:", a & b)          # 1  (0001)
print("OR:", a | b)           # 7  (0111)
print("XOR:", a ^ b)          # 6  (0110)
print("NOT:", ~a)             # -6
print("Left shift:", a << 1)  # 10
print("Right shift:", a >> 1) # 2

# Bitwise operators work on the binary representation of integers.
# For non-negative integers:
# left shift by n positions is equivalent to multiplying by 2**n.
# right shift by n positions is equivalent to floor-dividing by 2**n.

# Check whether a number is odd using its least significant bit.
number = 7
print("Is odd:", (number & 1) == 1)

# Do not confuse logical operators (and/or/not) with bitwise
# operators (&/|/~). They have different behavior and precedence.
