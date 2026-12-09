class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        # max = 0
        # for num in piles:
        #     if num >= max:
        #         max = num


        # l = 1
        # r = max

        # while l <= r:


        # speed = 1

        # while True:
        #     totalTime = 0
        #     for pile in piles:
        #         totalTime += math.ceil(pile / speed)
        #     if totalTime <= h:
        #         return speed
        #     speed += 1


        max_num = 0
        for pile in piles:
            if pile >= max_num:
                max_num = pile
        left = 1
        right = max_num
        speed = 1
        while left <= right:
            mid_speed = (left + right) // 2
            totalTime = 0
            for pile in piles:
                totalTime += math.ceil( pile / mid_speed)
            if totalTime <= h:
                speed = mid_speed
                right = mid_speed - 1
            else:
                left = mid_speed + 1
        return speed

                

                





