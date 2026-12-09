class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in "+-*/":
                stack.append(int(token))
            elif token == "+":
                stack.append(stack.pop() + stack.pop())
            elif token == "-":
                right = stack.pop()
                left = stack.pop()
                stack.append(left - right)
            elif token == "*":
                right = stack.pop()
                left = stack.pop()
                stack.append(left * right)
            elif token == "/":
                right = stack.pop()
                left = stack.pop()
                stack.append(int(left/right))
        return stack[0]

            