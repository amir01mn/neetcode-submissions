class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        list_s, list_t = list(s), list(t)



        def get_freq(l: list):
            freq = {}
            for char in l:
                freq[char] = 1 + freq.get(char, 0)
            return freq



        return get_freq(list_s) == get_freq(list_t)



        





            
        


        
