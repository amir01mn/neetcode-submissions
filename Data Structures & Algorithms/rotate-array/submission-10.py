class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # left = 0
        # right = - (k % len(nums))


        # for _ in range(k):

        #     nums[left], nums[right] = nums[right], nums[left]
        #     left += 1
        #     right += 1
        # return nums

        for _ in range(k):

            nums.insert(0,nums.pop())
        




