class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        

        def is_permutation(a: str, b: str):

            if len(a) != len(b):
                return False

            mp_a = {}
            mp_b = {}

            for char in a:
                mp_a[char] = 1 + mp_a.get(char, 0)
            for char in b:
                mp_b[char] = 1 + mp_b.get(char, 0)

            return mp_a == mp_b


        l = 0
        r = len(s1) - 1
        

        while r <= len(s2) - 1:
            a = s2[l:r+1]
            print(a)
            if is_permutation(a, s1):
                return True

            r += 1
            l += 1
        return False
