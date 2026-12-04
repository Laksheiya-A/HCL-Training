# 2. Given an array and an integer k, rotate the array to the right by k steps efficiently.

def reverse(arr, left, right):
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
def rotate_right(arr, k):
    n = len(arr)
    if n == 0:
        return arr
    k = k % n
    reverse(arr, 0, n - 1)
    reverse(arr, 0, k - 1)
    reverse(arr, k, n - 1)
    return arr
arr = [1, 2, 3, 4, 5, 6, 7]
k = 3
print(rotate_right(arr, k))
