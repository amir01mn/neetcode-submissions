class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_1 = {}
        for i in range(len(s)):
            if s[i] in seen_1:
                seen_1[s[i]] += 1
            else:
                seen_1[s[i]] = 1
       
        
        seen_2 = {}
        for i in range(len(t)):
            if t[i] in seen_2:
                seen_2[t[i]] += 1
            else:
                seen_2[t[i]] = 1

        return seen_1 == seen_2





            