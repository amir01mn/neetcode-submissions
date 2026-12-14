class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        check_set ={1}
        check_set.remove(1)

        for num in nums:
            if num in check_set:
                return True
            check_set.add(num)
        return False


        


        
