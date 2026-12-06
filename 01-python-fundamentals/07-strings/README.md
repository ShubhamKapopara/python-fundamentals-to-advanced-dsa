# Chapter 7: Strings in Python

## Learning Objectives

By the end of this chapter, you should be able to:

- Explain what strings are and how Python represents text.
- Create strings using single, double, and triple quotes.
- Access characters using positive and negative indexing.
- Extract portions of strings using slicing and step values.
- Explain string immutability.
- Use common string methods for searching, validating, cleaning, and transforming text.
- Perform concatenation, repetition, membership checks, and traversal.
- Split strings into lists and join iterable elements into strings.
- Format strings and solve common string-processing problems.
- Analyze basic time and auxiliary space complexity for string operations.

## Practice Files

1. **01_string_creation_and_basics.py**
   - Creating strings with single, double, and triple quotes.
   - Empty strings, length, concatenation, and repetition.

2. **02_string_indexing_and_slicing.py**
   - Positive and negative indexing.
   - Start, stop, and step values.
   - Reversing strings and common slicing patterns.

3. **03_string_immutability_and_operations.py**
   - String immutability and reassignment.
   - Concatenation, repetition, membership, and comparison.
   - Traversing strings with loops and enumerate().

4. **04_common_string_methods.py**
   - Case conversion: upper(), lower(), capitalize(), title(), swapcase().
   - Whitespace removal: strip(), lstrip(), rstrip().
   - replace(), find(), index(), count(), startswith(), endswith().

5. **05_string_validation_methods.py**
   - isalpha(), isdigit(), isalnum(), isspace().
   - islower(), isupper(), and istitle().
   - Using validation methods before conversion.

6. **06_split_join_and_formatting.py**
   - split(), rsplit(), and join().
   - f-strings and format().
   - Formatting numbers, alignment, and width.

7. **07_string_traversal_and_patterns.py**
   - Iterating through strings.
   - Counting vowels and characters.
   - Character frequency, palindrome checks, and building result strings.

8. **08_strings_practice.py**
   - Reverse strings and check palindromes.
   - Count vowels, consonants, digits, and spaces.
   - Character frequency, anagrams, duplicate removal, and word counting.
   - Analyze time and auxiliary space complexity.

## Questions and Answers

### 1. What is a string in Python?

A string is an immutable sequence of Unicode characters used to represent text. Its built-in type is str.

### 2. How can you create a string?

Use single quotes, double quotes, or triple quotes. Triple quotes can span multiple lines and are also commonly used for docstrings.

### 3. What does len() return for a string?

It returns the number of characters in the string.

### 4. What is string indexing?

Indexing accesses one character by position. Positive indexes begin at 0; negative indexes begin at -1 from the end.

### 5. What is string slicing?

Slicing extracts part of a string using the pattern string[start:stop:step]. The start is included and the stop is excluded.

### 6. How do you reverse a string using slicing?

Use a step of -1: text[::-1].

### 7. Are strings mutable or immutable?

Strings are immutable. You cannot replace an individual character in an existing string. You can create a new string and assign it to the variable.

### 8. What is the difference between + and * with strings?

The + operator concatenates strings. The * operator repeats a string.

### 9. How do in and not in work with strings?

They check whether a character or substring is present and return a Boolean value.

### 10. Are string comparisons case-sensitive?

Yes. For example, "Python" and "python" are not equal. Convert both strings to a common case for a case-insensitive comparison.

### 11. What is the difference between find() and index()?

Both return the position of the first matching substring. find() returns -1 if it is not found; index() raises ValueError.

### 12. What is the difference between strip(), lstrip(), and rstrip()?

strip() removes whitespace (by default) from both ends. lstrip() removes it from the left, and rstrip() removes it from the right. They do not remove characters from the middle.

### 13. Does replace() modify the original string?

No. Strings are immutable, so replace() returns a new string.

### 14. What does split() do?

It divides a string into a list of pieces. With no separator, it splits on runs of whitespace.

### 15. What does join() do?

It combines an iterable of strings into one string, placing the calling string between the elements.

### 16. What is the difference between split() and join()?

split() converts a string into a list of pieces. join() combines strings from an iterable into one string.

### 17. What are string validation methods?

They test string properties and return Boolean values. Examples include isalpha(), isdigit(), isalnum(), and isspace(). Empty strings generally return False for these tests.

### 18. What is an f-string?

An f-string is prefixed with f or F and allows expressions to be embedded inside braces, making formatted output readable.

### 19. How do you iterate through a string?

Use a for loop, such as for character in text, to visit each character.

### 20. What is the time complexity of traversing a string?

For a string of length n, visiting each character once takes O(n) time. The loop can use O(1) auxiliary space if it does not build another collection or string.

### 21. What is a palindrome?

A palindrome reads the same forward and backward. A simple check is text == text[::-1]. Decide whether case, spaces, and punctuation should be ignored.

### 22. What is the difference between a substring and a subsequence?

A substring is a contiguous part of a string. A subsequence preserves character order but may skip characters.

### 23. What does count() return?

It returns the number of non-overlapping occurrences of a substring.

### 24. Why can repeated string concatenation in a loop be inefficient?

Strings are immutable, so concatenation may create a new string each time. For many pieces, collecting them in a list and using join() is often more efficient.

### 25. What is the difference between a character and a byte?

A Python string stores Unicode text. Encoding converts text into bytes, for example with text.encode("utf-8"). Decoding converts bytes back into text.

## Quick Interview Revision

| Concept | Remember |
|---|---|
| String type | str |
| String nature | Immutable Unicode sequence |
| Length | len(text) |
| First / last character | text[0] / text[-1] |
| Slice syntax | text[start:stop:step] |
| Reverse | text[::-1] |
| Membership | in, not in |
| Concatenation / repetition | + / * |
| Search | find(), index() |
| Replace | replace() |
| Trim outer whitespace | strip() |
| Split into a list | split() |
| Join strings | separator.join(iterable) |
| Case conversion | upper(), lower(), title() |
| Validation | isalpha(), isdigit(), isalnum() |
| Formatting | f-strings, format() |
| Full traversal | O(n) time |
| Auxiliary space | Depends on whether a result is created |

**Important:** String methods such as upper(), replace(), and strip() return new strings; they do not modify the original string. Be able to identify whether a method returns a string, Boolean, integer, or list.
