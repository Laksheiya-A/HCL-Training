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


# Approach 3 : Selection Sort Implementation

arr = ["apple", "hi", "banana", "cat", "elephant"]
n = len(arr)
for i in range(n):
    min_idx = i
    for j in range(i+1, n):
        if len(arr[j]) < len(arr[min_idx]):
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print(arr)


# Approach 4 : Insertion Sort Implementation

arr = ["apple", "hi", "banana", "cat", "elephant"]
n = len(arr)
for i in range(1, n):
    key = arr[i]
    j = i - 1
    while j >= 0 and len(arr[j]) > len(key):
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key
print(arr)

# Approach 5 : Shell Sort Implementation

arr = ["apple", "hi", "banana", "cat", "elephant"]
n = len(arr)
gap = n // 2
while gap > 0:
    for i in range(gap, n):
        temp = arr[i]
        j = i
        while j >= gap and len(arr[j-gap]) > len(temp):
            arr[j] = arr[j-gap]
            j -= gap
        arr[j] = temp
    gap //= 2
print(arr)

