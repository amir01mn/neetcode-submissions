class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        seen = set()
        i = 0
        while i < len(nums):
            if nums[i] not in seen:
                seen.add(nums[i])
            else:
                del nums[i]
                print(nums)
                continue
            i += 1
        return len(nums)
