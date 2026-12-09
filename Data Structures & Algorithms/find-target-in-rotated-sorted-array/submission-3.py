class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # left = 0
        # right = len(nums) - 1

        # if target == nums[0]:
        #     return nums[0]
        # if target == nums[-1]:
        #     return nums[-1]

        # while left <= right:

        #     mid = (left + right) // 2
        #     if nums[mid] == target:
        #         return nums[mid]
        #     if nums[mid] < nums[right]:
        #         if target > nums[mid]:

        def binary_search(numbers, left, right, target):
            
            while left <= right:
                mid = (left + right) // 2
                if numbers[mid] == target:
                    return mid
                elif target > numbers[mid]:
                    left = mid + 1
                else:
                    right = mid - 1

            return -1
        

        
        
        l = 0
        r = len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1
        
        if l == 0:
            left = 0
            right = len(nums) - 1
            return binary_search(nums, left, right, target)

        result = binary_search(nums, l, len(nums) - 1, target)
        if result != -1:
            return result
        else:
            return binary_search(nums, 0, l - 1, target)






        