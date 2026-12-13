class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        mp_a = {}
        for char in s1:
            mp_a[char] = 1 + mp_a.get(char, 0)
        
        char_list = list(s2)
        l = 0
        r = len(s1) - 1
        sliding_map = {}
        for i in range(r + 1):
            sliding_map[char_list[i]] = 1 + sliding_map.get(char_list[i], 0)
        
        if sliding_map == mp_a:
            return True

        while r <= len(s2) - 2:
            r += 1
            print(sliding_map)
            sliding_map[char_list[r]]  = 1 + sliding_map.get(char_list[r], 0)
            sliding_map[char_list[l]] -= 1
            if sliding_map[char_list[l]] == 0:
                del sliding_map[char_list[l]]
            l += 1
            if sliding_map == mp_a:
                return True


            
        return False
