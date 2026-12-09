class Solution:
    def isValid(self, s: str) -> bool:

        check = { ")" : "(" , "}" : "{" , "]" : "[" }

        stack = []

        for char in s:
            
            if char in "({[":
                stack.append(char)
        
            if char in ")}]":
                if len(stack) == 0 or check[char] != stack[-1]:
                    return False
                stack.pop()

        return len(stack) == 0
            
                
                     


    