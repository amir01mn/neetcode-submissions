class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        for _ in range(len(nums)):
            check = False
            for i in range(len(nums) - 1):
                
                if nums[i] > nums[i + 1]:
                    nums[i], nums[i+1] = nums[i+1], nums[i]
                    check = True
            if check == False:
                return nums
        return nums
