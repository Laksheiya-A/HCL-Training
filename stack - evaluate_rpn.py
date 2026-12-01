# 4. Given tokens of an RPN expression (e.g., ["2", "1", "+", "3", "*"]), use a list as a stack to compute the result.

def evaluate_rpn(tokens):
    stack = []
    for token in tokens:
        if token not in ["+", "-", "*", "/"]:
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                result = a + b
            elif token == "-":
                result = a - b
            elif token == "*":
                result = a * b
            else:
                quotient = abs(a) // abs(b)
                if (a < 0) != (b < 0):
                    quotient = -quotient
                result = quotient
            stack.append(result)
    return stack.pop()
tokens = ["2", "1", "+", "3", "*"]
print(evaluate_rpn(tokens))
