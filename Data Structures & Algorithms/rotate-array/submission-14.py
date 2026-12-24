class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        num2 = [num for num in nums]
        rotated_index = [0] * len(nums)
        for i in range(len(nums)):
            rotated_index[i] = k + i if k + i < len(nums) else (k + i) % len(nums)
        for i in range(len(nums)):
            nums[rotated_index[i]] = num2[i]

        




