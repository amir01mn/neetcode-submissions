class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        check = {}
        
        for i in range(len(nums)):
            check[nums[i]] = i
        for i, num in enumerate(nums):
            if check[num] != i:
                return True
        return False




        
