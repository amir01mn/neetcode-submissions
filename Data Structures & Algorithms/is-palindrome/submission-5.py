class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        final = ""
        for char in s:
            if char.isalnum():
                final += char.lower()
        print(final)

        i = 0
        j = len(final) -1
        while i<= j:
            if final[i] != final[j]:
                return False
            i += 1
            j -= 1
        return True