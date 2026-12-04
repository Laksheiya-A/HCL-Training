# 5. For a circular array A (the element after the last is the first), compute the Next Greater Element for each index using a stack.


def next_greater_element(arr):
    n = len(arr) 
    ans = [-1] * n   
    stack = []  
    
    # Traverse the array backwards twice to simulate the circular nature of the array
    for i in range(2 * n - 1, -1, -1):  
        index = i % n 
        
        # Remove elements from the stack that are less than or equal to the current element
        while stack and stack[-1] <= arr[index]: 
            stack.pop()

        # If we are in the first pass (i < n), we can set the answer for this index
        if i < n:
            if stack:  
                ans[index] = stack[-1] 
        stack.append(arr[index]) 
    return ans 


# Example:
arr = [1, 2, 1, 3]
result = next_greater_element(arr)
print("Input:", arr)
print("Output:", result)


# Approach: Monotonic Decreasing Stack 

#  Example:
#  Input: [1, 2, 1, 3]

#  For 1 (index 0): Next greater is 2
#  For 2 (index 1): Next greater is 3 - we skip 1 because 1 < 2
#  For 1 (index 2): Next greater is 3
#  For 3 (index 3): No greater element even after going circular, so -1

#  Output: [2, 3, 3, -1]
