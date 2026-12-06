# Chapter 7: Strings in Python
# File 6: Split, Join, and Formatting

# split() divides a string into a list.
colors_text = "red,green,blue"
colors = colors_text.split(",")
print(colors)

# Without a separator, split() groups whitespace-separated words.
sentence = "Python is easy to read"
words = sentence.split()
print(words)

# maxsplit limits the number of splits.
print("one-two-three-four".split("-", 2))

# rsplit() splits from the right.
print("one-two-three-four".rsplit("-", 1))

# join() combines an iterable of strings.
print(" | ".join(colors))
print("-".join(["2026", "12", "06"]))

# The items passed to join() must be strings.
numbers = [1, 2, 3]
number_text = ", ".join(str(number) for number in numbers)
print(number_text)

# f-strings embed expressions inside braces.
name = "Alex"
score = 92.5
print(f"{name} scored {score:.1f}%.")

# format() is another formatting option.
print("{} scored {:.1f}%.".format(name, score))

# Alignment and width.
print(f"{'Item':<10}{'Price':>8}")
print(f"{'Book':<10}{12.5:>8.2f}")
