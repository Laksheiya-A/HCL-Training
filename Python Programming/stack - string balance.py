# 3. Given a string of brackets like "({[]})", use a list as a stack to determine if the string is balanced.

def is_balanced(s):
    stack = []
    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack:
                return False
            if stack.pop() != pairs[char]:
                return False
        else:
            return False
    return len(stack) == 0
s = "({[]})"
print(is_balanced(s))
