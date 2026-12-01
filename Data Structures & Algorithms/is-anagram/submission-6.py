class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # def get_key(string: str):
        #     frrq_map = {}
        #     char_list = list(string)
        #     for char in char_list:
        #         frrq_map[char] = frrq_map.get(char, 0) + 1
        #     return frrq_map
        # if len(s) != len(t):
        #     return False
        # s_map = get_key(s)
        # t_map = get_key(t)

        # return s_map == t_map

        char_list_s = list(s)
        char_list_t = list(t)
        freq_map_s = {}
        freq_map_t = {}

        for char in char_list_s:
            freq_map_s[char] = freq_map_s.get(char, 0) +1

        for char in char_list_t:
            freq_map_t[char] = freq_map_t.get(char, 0) + 1

        return freq_map_s == freq_map_t
        



        
