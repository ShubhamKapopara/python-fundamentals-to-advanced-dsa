# Combined conditional statement practice

# 1. Positive, negative, or zero
number = int(input("Enter a number: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 2. Even or odd
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3. Largest of three numbers
first = float(input("First number: "))
second = float(input("Second number: "))
third = float(input("Third number: "))
if first >= second and first >= third:
    largest = first
elif second >= first and second >= third:
    largest = second
else:
    largest = third
print("Largest:", largest)

# 4. Eligibility check
age = int(input("Age: "))
has_permission = input("Permission? (yes/no): ").strip().lower()
if age >= 18:
    if has_permission == "yes":
        print("Eligible")
    else:
        print("Permission required")
else:
    print("Age requirement not met")

# 5. Leap year
year = int(input("Year: "))
if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")

# Additional exercises: triangle validity, shipping cost, calculator,
# vowel/consonant check, and grade calculation with input validation.
