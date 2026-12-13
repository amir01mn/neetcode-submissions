class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        mp_a = {}
        for char in s1:
            mp_a[char] = 1 + mp_a.get(char, 0)
        

        def is_permutation(b: str):

            



            if len(a) != len(b):
                return False

            
            mp_b = {}

            for char in b:
                mp_b[char] = 1 + mp_b.get(char, 0)

            return mp_a == mp_b


        l = 0
        r = len(s1) - 1
        

        while r <= len(s2) - 1:
            a = s2[l:r+1]
            if is_permutation(a):
                return True

            r += 1
            l += 1
        return False
