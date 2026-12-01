class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        frec_dict = {}

        for num in nums:
            frec_dict[num] = frec_dict.get(num, 0) + 1
        for value in frec_dict.values():
            if value >=2 :
                return True
        return False

            
