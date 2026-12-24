class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        num_2 = [num for num in nums]
        print(num_2)
        k = k % len(nums)
        right = -k
        for i in range(k):
            nums[i] = num_2[right % len(nums)]
            right += 1
        print(num_2)
        left = 0
        for i in range(k, len(nums)):
            nums[i] = num_2[left]
            left +=1 

