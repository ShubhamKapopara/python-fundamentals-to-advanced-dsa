# Chapter 7: Strings in Python
# File 7: String Traversal and Patterns

text = "Programming"

# Count characters using a loop.
count = 0
for character in text:
    count += 1
print("Character count:", count)

# Count vowels (case-insensitive).
vowels = "aeiou"
vowel_count = 0

for character in text.lower():
    if character in vowels:
        vowel_count += 1

print("Vowel count:", vowel_count)

# Build a new string by collecting pieces.
characters = []
for character in text:
    characters.append(character.upper())

result = "".join(characters)
print("Uppercase:", result)

# Count the frequency of each character.
frequency = {}
for character in text.lower():
    frequency[character] = frequency.get(character, 0) + 1

print("Character frequency:", frequency)

# Check a simple palindrome.
candidate = "level"
print("Is palindrome:", candidate == candidate[::-1])

# Time complexity note:
# Visiting each of n characters once takes O(n) time.
# The frequency dictionary can use O(k) space,
# where k is the number of distinct characters.
