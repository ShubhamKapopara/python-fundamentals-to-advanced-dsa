# match-case requires Python 3.10 or newer.
# It matches a subject against patterns and runs the first matching case.

day = 2
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Invalid day")

# Underscore is a wildcard pattern; | combines alternative patterns.
command = "start"
match command:
    case "start":
        print("Starting...")
    case "stop":
        print("Stopping...")
    case "pause":
        print("Pausing...")
    case _:
        print("Unknown command.")

# Use if/elif for ranges and complex Boolean conditions.
# Practice: menu, month-name lookup, and command handler.
