class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        survives = []
        survives.append(asteroids[0])

        # 6, 2, 4, 3, -5, 4
        # 5, -3, -2, 6

        i = 1

        
        while i < len(asteroids):
            if len(survives) > 0 and survives[-1] > 0 and asteroids[i] < 0 :


                if abs(asteroids[i]) > abs(survives[-1]):
                    while len(survives) > 0 and survives[-1] > 0 and abs(asteroids[i]) > abs(survives[-1]):

                        del survives[-1]
                    if len(survives) > 0 and survives[-1] > 0 and abs(asteroids[i]) < abs(survives[-1]):
                        i += 1
                    elif len(survives) > 0 and survives[-1] > 0 and abs(asteroids[i]) == abs(survives[-1]):
                        del survives[-1]
                        i += 1
                    else:
                        survives.append(asteroids[i])
                        i += 1
                elif abs(asteroids[i]) < abs(survives[-1]):
                    i += 1
                else: 
                    del survives[-1]
                    i += 1
            else:
                survives.append(asteroids[i])
                i += 1
        return survives



