class Solution:
    def evalRPN(self, tokens: List[str]) -> int:


        stack = []
        
        for token in tokens: 
            if token not in ["+", "-", "*", "/"]:
                stack.append(int(token))
            elif token == "+":
                operation = stack.pop() + stack.pop()
                stack.append(operation)
            elif token == "-":
                right = stack.pop()
                left = stack.pop()
                operation = left - right
                stack.append(operation)
            elif token == "*":
                operation = int(stack.pop()) * int(stack.pop())
                stack.append(operation)
                
            elif token == "/":
                right = stack.pop()
                left = stack.pop()

                operation = int(left / right)
                stack.append(operation)
        return stack.pop()

            


