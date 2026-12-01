# 7. Given an array and a window size k, find the maximum element in each sliding window.

# Window slides by 1 position each time, from left to right.

# Example:
# Input: arr = [1, 3, -1, -3, 5, 3, 6, 7], k = 3
# Windows:
# [1, 3, -1] -> Max = 3
# [3, -1, -3] -> Max = 3
# [-1, -3, 5] -> Max = 5
# [-3, 5, 3] -> Max = 5
# [5, 3, 6] -> Max = 6
# [3, 6, 7] -> Max = 7
# Output: [3, 3, 5, 5, 6, 7]

# Approach:
# 1. Use a deque to store indexes of useful elements for each window.
# 2. For each element, remove indexes that are out of the current window.
# 3. Remove all smaller elements from the back of the deque, as they cannot be the maximum if the current element is larger.    
# 4. Add the current index to the deque.
# 5. If the window is formed (i >= k - 1), the front of the deque is the maximum for that window.

from collections import deque

def max_sliding_window(arr, k):
    n = len(arr)
    if n == 0 or k == 0:
        return []
    
    dq = deque()  # stores indexes
    result = []

    for i in range(n): 
        # 1. Remove indexes that are out of current window
        if dq and dq[0] <= i - k:
            dq.popleft()

        # 2. Remove all smaller elements from the back
        # They can never be max because current element is bigger and newer
        while dq and arr[dq[-1]] <= arr[i]:
            dq.pop()

        # 3. Add current index
        dq.append(i)

        # 4. If window is formed, front is the max
        if i >= k - 1:
            result.append(arr[dq[0]])

    return result

arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
result = max_sliding_window(arr, k)
print("Input:", arr)
print("Window size k:", k)
print("Output:", result)


# Time Complexity: O(n) where n is the number of elements in the array
# Space Complexity: O(k) where k is the size of the sliding window

