class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        list_s, list_t = list(s), list(t)

        freq_s = {}
        freq_t = {}

        for char in list_s:
            freq_s[char] = 1 + freq_s.get(char, 0)
        for char in list_t:
            freq_t[char] = 1 + freq_t.get(char, 0)

        return freq_s == freq_t



        





            
        


        
