class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded = ""
        for i in range(len(strs)):
            count = len(strs[i])
            encoded += str(count) + "#" + strs[i]
        return encoded





    def decode(self, s: str) -> List[str]:

        result = []
        i = 0
        while i < len(s):
            j=i

            while s[j] != "#":
                j += 1

            count = int(s[i:j])
            s = s[j+1:]
            result.append(s[:count])
            s = s[count:]
        
        return result








