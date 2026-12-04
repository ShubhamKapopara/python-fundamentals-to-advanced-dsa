# if checks the first condition; elif checks alternatives; else is the fallback.

score = 82
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# Only the first matching branch in this chain executes.
number = int(input("Enter an integer: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Independent if statements are evaluated separately.
value = 12
if value > 0:
    print("Positive")
if value % 2 == 0:
    print("Even")

# Practice: calculator menu, percentage-to-grade, and leap-year checker.
