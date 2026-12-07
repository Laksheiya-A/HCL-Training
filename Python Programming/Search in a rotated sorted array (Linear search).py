# Search in a rotated sorted array 

# Approach: Linear Search

def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [4, 5, 6, 7, 1, 2, 3]
target = 2
result = search(arr, target)
print("Element found at index:", result)
