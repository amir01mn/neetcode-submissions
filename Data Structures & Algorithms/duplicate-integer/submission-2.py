class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        frec_dict = {}

        for num in nums:
            if num not in frec_dict:
                frec_dict[num] = 1
                continue
            frec_dict[num] += 1
        for value in frec_dict.values():
            if value >=2 :
                return True
        return False

            
