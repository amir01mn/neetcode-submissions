class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        list_char = list(s)

        charSet = set()

        l = 0
        r = 0
        res = 0

        for r in range(len(list_char)):

            while list_char[r] in charSet:
                charSet.remove(list_char[l])
                l += 1
            charSet.add(list_char[r])
            res = max(res, r - l + 1)

        return res
        
        
        



            



        