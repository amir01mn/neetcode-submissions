class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        maximum = 0
        summs = 0
        for weight in weights:
            maximum = max(maximum, weight)
            summs += weight
        print(summs)
        print(maximum)

        left = maximum
        right = summs
        least_cap = -1

        while left <= right:

            middle = (left + right) // 2
            day = 1
            cap = 0
            for weight in weights:
                cap += weight
                if cap > middle:
                    day += 1
                    cap = weight
            if day <= days:
                least_cap = middle
                right = middle - 1
            else:
                left = middle + 1
        return least_cap





            



        

