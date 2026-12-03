# Chapter 4 - Operators
# File 3: Assignment and augmented assignment operators

# The = operator assigns a value to a variable.
score = 10
print("Initial score:", score)

# Augmented assignment updates a variable using its current value.
score += 5   # Same idea as score = score + 5
print("After += 5:", score)

score -= 2   # score = score - 2
print("After -= 2:", score)

score *= 3   # score = score * 3
print("After *= 3:", score)

score /= 2   # score = score / 2
print("After /= 2:", score)

# Other augmented assignment operators:
number = 17
number //= 5
print("Floor division assignment:", number)

number = 17
number %= 5
print("Modulus assignment:", number)

number = 2
number **= 3
print("Exponent assignment:", number)

# Multiple assignment.
a, b = 10, 20
a, b = b, a  # Swap values without a temporary variable
print("Swapped:", a, b)

# Assignment (=) is different from comparison (==).
