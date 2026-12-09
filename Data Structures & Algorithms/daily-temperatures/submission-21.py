class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)

        
        list_temp = []
        for i in range(0, len(temperatures)):
            list_temp.append((temperatures[i], i))
        stack = [list_temp[0]]


        for temp in list_temp:


            while len(stack) != 0 and temp[0] > stack[-1][0] :
                i = stack[-1][1]
                res[i] = temp[1] - i
                stack.pop()
            stack.append(temp)

                


            if temp[0] <= stack[-1][0]:
                stack.append(temp)
            
        return res



