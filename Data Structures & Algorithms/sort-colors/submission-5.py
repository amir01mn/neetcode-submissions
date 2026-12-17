class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def merge_sort(nums: List[int]):
            if len(nums) == 1:
                return nums
            nums_l = nums[0:len(nums) // 2]
            nums_r = nums[len(nums)//2: len(nums)]

            nums_l = merge_sort(nums_l)
            nums_r = merge_sort(nums_r)

            return merge(nums_l, nums_r)
        
        def merge(nums_l, nums_r):

            i = j = k = 0
            
            n = len(nums_l)
            m = len(nums_r)
            res = [0] * (n + m)

            while i < len(nums_l) and j < len(nums_r):
                if nums_l[i] <= nums_r[j]:
                    res[k] = nums_l[i]
                    i += 1
                    k += 1
                else:
                    res[k] = nums_r[j]
                    j += 1
                    k += 1
                
            while i < len(nums_l):
                res[k] = nums_l[i]
                i += 1
                k += 1
            while j < len(nums_r):
                res[k] = nums_r[j]
                j += 1
                k += 1
            return res

        nums[:] = merge_sort(nums)


