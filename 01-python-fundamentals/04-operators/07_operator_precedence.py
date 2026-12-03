# Chapter 4 - Operators
# File 7: Operator precedence and associativity

# Parentheses can make the intended order explicit.
print(2 + 3 * 4)       # 14: multiplication first
print((2 + 3) * 4)     # 20: parentheses first

# Exponentiation has higher precedence than unary minus.
print(-2 ** 2)         # -4, interpreted as -(2 ** 2)
print((-2) ** 2)       # 4

# Exponentiation groups from right to left.
print(2 ** 3 ** 2)     # 512, interpreted as 2 ** (3 ** 2)

# Most arithmetic operators at the same precedence level
# group from left to right.
print(20 / 5 * 2)      # 8.0

# Comparison, logical not, and, or have different precedence.
print(5 > 2 and 10 > 3)  # True
print(not (5 > 2))       # False

# A practical expression.
age = 24
has_ticket = True
allowed = age >= 18 and has_ticket
print("Can enter:", allowed)

# When an expression is complex, use parentheses for readability.
