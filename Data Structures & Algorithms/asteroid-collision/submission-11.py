class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        i = 0
        while i < len(asteroids) - 1:
            if asteroids[i] > 0 and asteroids[i+1] < 0:
                if abs(asteroids[i]) > abs(asteroids[i+1]):
                    del asteroids[i+1]
                elif abs(asteroids[i]) < abs(asteroids[i+1]):
                    del asteroids[i]
                    i = max(0, i - 1)
                else:
                    del asteroids[i:i+2]
                    i = max(0, i - 1)
                    
            else:
                i += 1

        return asteroids