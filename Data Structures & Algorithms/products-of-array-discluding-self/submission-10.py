class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # all_multiply = 1
        # result = []
        # zeros = 0

        # for i in range(len(nums)):
        #     if nums[i] == 0:
        #         zeros += 1
        #         if zeros ==2: 
        #             return [0] * len(nums)
        #     else:
        #         all_multiply *= nums[i]

        # if zeros == 1:

        #     result = [0] * len(nums)
            
        #     result[nums.index(0)] = all_multiply

        # else:
        #     for num in nums:
        #         result.append(all_multiply // num + 1)
        # return result
        result = []
        prefix = [1]
        suffix = [1] * len(nums)
        product = 1
        for num in nums:
            product *= num
            prefix.append(product)
        prefix.pop()

        

        for i in range( len(nums) -2,-1, -1 ):

            suffix[i] = nums[i+1] * suffix[i+1]

        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])
        return result



            