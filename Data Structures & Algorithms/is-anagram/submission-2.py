class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def get_key(string: str):
            frrq_map = {}
            char_list = list(string)
            for char in char_list:
                frrq_map[char] = frrq_map.get(char, 0) + 1
            return frrq_map
        if len(s) != len(t):
            return False
        s_map = get_key(s)
        t_map = get_key(t)

        for k, v in s_map.items():
            if k not in t_map:
                return False
            elif v != t_map[k]:
                return False
        return True


        
