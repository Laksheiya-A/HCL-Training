# 5. For a circular array A (the element after the last is the first), compute the Next Greater Element for each index using a stack.


def next_greater_element(arr):
    n = len(arr)  #size of array
    ans = [-1] * n   # answer array initialized to -1
    stack = []  # empty stack to keep track of elements for which we haven't found the next greater element yet
    
    # Traverse the array backwards twice to simulate the circular nature of the array
    for i in range(2 * n - 1, -1, -1):  
        index = i % n  # get the actual index in the original array

        # Remove elements from the stack that are less than or equal to the current element
        while stack and stack[-1] <= arr[index]: 
            stack.pop()

        # If we are in the first pass (i < n), we can set the answer for this index
        if i < n:
            if stack:  # If the stack is not empty, the top element is the next greater element for arr[index]
                ans[index] = stack[-1] 
        stack.append(arr[index]) # Push the current element onto the stack for next iterations
    return ans 


# Example:
arr = [1, 2, 1, 3]
result = next_greater_element(arr)
print("Input:", arr)
print("Output:", result)


# Approach: Monotonic Decreasing Stack (maintain a stack in decreasing order from bottom to top)


#  1. Create an answer array and initialize every position to -1.
#  2. Create an empty stack.
#  3. Traverse the array backwards, twice.
#  4. For every element, remove all stack elements that are smaller than or equal to the current element.
#  5. If the stack is not empty, its top element is the Next Greater Element.
#  6. Push the current element into the stack.
#  7. Repeat until all original array positions have their answers.


#  Example:
#  Input: [1, 2, 1, 3]

#  For 1 (index 0): Next greater is 2
#  For 2 (index 1): Next greater is 3 - we skip 1 because 1 < 2
#  For 1 (index 2): Next greater is 3
#  For 3 (index 3): No greater element even after going circular, so -1

#  Output: [2, 3, 3, -1]