class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:


        all_positions = [[position[i], speed[i]] for i in range(0, len(position))]



        all_positions.sort()



        stack = []

        for pos in all_positions:
            while len(stack) != 0 and pos[1] < stack[-1][1]:
                if ((target - stack[-1][0]) / stack[-1][1]) <= ((target - pos[0]) / pos[1]):
                    stack.pop()
                else:
                    break

            stack.append(pos)

        return len(stack)


