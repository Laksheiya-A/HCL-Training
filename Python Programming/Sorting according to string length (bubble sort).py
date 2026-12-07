# Given a list of strings, sort them according to their length (shortest to longest) using an efficient sorting technique.

# Approach 1 : using built-in function

words = ["apple", "hi", "banana", "cat", "elephant"]
result = sorted(words, key=len)
print("Original List:", words)
print("Sorted List:", result)


# Approach 2 : Bubble Sort Implementation

words = ["apple", "hi", "banana", "cat"]
n = len(words)
for i in range(n):
    for j in range(n - i - 1):
        if len(words[j]) > len(words[j + 1]):
            words[j], words[j + 1] = words[j + 1], words[j]
print("Sorted List:", words)
