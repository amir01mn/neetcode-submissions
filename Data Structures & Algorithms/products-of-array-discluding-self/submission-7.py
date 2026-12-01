class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        all_multiply = 1
        result = []
        zeros = 0
        print(result)
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
                if zeros ==2: 
                    return [0] * len(nums)
            else:
                all_multiply *= nums[i]

        if zeros ==1:

            result = [0] * len(nums)
            
            result[nums.index(0)] = all_multiply

        else:
            for num in nums:
                result.append(all_multiply // num)
        return result

        