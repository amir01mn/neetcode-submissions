class Solution:
    def findMin(self, nums: List[int]) -> int:
        # left = 0
        # right = len(nums) - 1
        # minimum = 0
        # while left <= right:
        #     mid = (left + right) // 2
        #     if nums[mid + 1] < nums[mid]:
        #         return nums[mid + 1]
        #     else:
        #         right = mid - 1


        # while left < right:

        #     mid = (left + right) // 2

        #     if nums[mid] < nums[right]:
        #         right = mid
        #     else:
        #         left = mid + 1
        # return nums[left]

        left = 0
        right = len(nums) - 1
        if nums[0] < nums[-1]: return nums[0]
        while left <= right:
            if left == right:
                return nums[left]
            mid = (left + right ) // 2
            if nums[mid] < nums[right]:
                if nums[mid] < nums[mid - 1]:
                    return nums[mid]
                right = mid - 1
            else:
                left = mid + 1
            




