class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:


        
        
        def merge_sort(nums: List[int]):

            
            if len(nums) == 1:
                return nums
            nums_l =merge_sort(nums[0:len(nums) //2]) 

            nums_r = merge_sort(nums[len(nums)//2: len(nums)])

            return merge(nums_l, nums_r)
        
        def merge(nums_l: List[int],nums_r: List[int] ):
            i = j = k = 0

            n = len(nums_l)
            m = len(nums_r)
            res = [0] * (n + m)
            while i < n and j < m:
                if nums_l[i] <= nums_r[j]:
                    res[k] = nums_l[i]
                    i += 1
                    k +=1
                else:
                    res[k] = nums_r[j]
                    j += 1
                    k +=1
            while i < n:
                res[k] = nums_l[i]
                i +=1
                k +=1
            while j < m:
                res[k] = nums_r[j]
                j +=1
                k +=1
            return res
        
        return merge_sort(nums)








            





