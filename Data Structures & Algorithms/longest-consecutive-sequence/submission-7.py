class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)
        
        # result = 1
        # for i in range(len(nums)):

        #     conseq = 1
        #     current_num = nums[i]
        #     while current_num + 1 in nums:
        #         current_num += 1
        #         conseq += 1
        #     if conseq > result:
        #         result = conseq
            

             
        
        # return result

        set_nums = set(nums)

        result = 1


        for num in set_nums:
            if num - 1 not in set_nums:
                conseq = 1
                current_num =  num
                while current_num + 1 in set_nums:
                    conseq += 1
                    current_num += 1
                if conseq > result:
                    result = conseq
        return result




            

        

        
        
