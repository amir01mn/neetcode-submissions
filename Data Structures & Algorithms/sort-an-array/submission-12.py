class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        for i in range(len(nums) - 1):
            min_num = math.inf
            min_index = 0
            for j in range(i, len(nums)):
                if nums[j] < min_num:
                    min_num = nums[j]
                    min_index = j
            nums[i], nums[min_index] = nums[min_index], nums[i]
        return nums




