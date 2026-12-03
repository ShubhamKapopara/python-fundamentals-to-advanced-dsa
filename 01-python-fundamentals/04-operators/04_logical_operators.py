# Chapter 4 - Operators
# File 4: Logical operators

# and: True only when both operands are truthy.
print(True and True)    # True
print(True and False)   # False

# or: True when at least one operand is truthy.
print(False or True)    # True
print(False or False)   # False

# not: reverses truth value.
print(not True)         # False
print(not False)        # True

age = 25
has_id = True
print(age >= 18 and has_id)

is_weekend = False
is_holiday = True
print(is_weekend or is_holiday)

# Python uses short-circuit evaluation.
# With 'and', the second operand is skipped if the first is falsy.
# With 'or', the second operand is skipped if the first is truthy.
def check():
    print("check() was called")
    return True

print(False and check())  # check() is not called
print(True or check())    # check() is not called

# and/or return one of their operands, not necessarily True or False.
print("" or "Default name")  # Default name
print("Python" and 100)      # 100

# Use bool() to explicitly test truthiness.
print(bool([]))       # False
print(bool([1, 2]))   # True
