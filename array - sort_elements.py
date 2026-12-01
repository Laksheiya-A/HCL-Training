#1.	Given an array containing only 0, 1, and 2. Sort it without using any built-in sort functions.

def sort_elements(arr):
    low = 0
    mid = 0
    high = len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr
arr = [2, 0, 2, 1, 1, 0]
print(sort_elements(arr))


# Approach: 3-Pointers