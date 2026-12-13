class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        list_char = list(s)
        no_duplicate = set()

        l = 0
        res = 0
        r = 0

        for r in range(0, len(list_char)):

            if list_char[r] in no_duplicate:
                if len(no_duplicate) >= res:
                    res = len(no_duplicate)
                while list_char[r] in no_duplicate:
                    no_duplicate.remove(list_char[l])
                    l += 1
                no_duplicate.add(list_char[r])
            else:
                no_duplicate.add(list_char[r])
        if len(no_duplicate) >= res:
            res = len(no_duplicate)
        
        return res

            



        