class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        for num in nums: 
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1

        result = []
        for _ in range(k):
            maximum = 0
            number = 0
            for num, freq in seen.items():
                
                
                if freq > maximum:
                    maximum = freq
                    number = num

            result.append(number)

            del seen[number]

        return result



