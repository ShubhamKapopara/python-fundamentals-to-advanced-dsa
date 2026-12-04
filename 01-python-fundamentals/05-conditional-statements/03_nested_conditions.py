# A nested if is an if statement inside another conditional block.

age = 22
has_id = True
if age >= 18:
    if has_id:
        print("Entry allowed.")
    else:
        print("Please show your ID.")
else:
    print("You must be at least 18.")

# Example with multiple decision levels.
username = "student"
password = "python123"
account_active = True
if username == "student":
    if password == "python123":
        if account_active:
            print("Login successful.")
        else:
            print("Account inactive.")
    else:
        print("Incorrect password.")
else:
    print("Username not found.")

# Simple conditions can often be combined with logical operators.
if age >= 18 and has_id:
    print("Entry allowed.")

# Practice: course eligibility, login checks, and ticket pricing.
