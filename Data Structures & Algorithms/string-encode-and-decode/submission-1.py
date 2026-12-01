class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for str in strs:
            l = len(str)
            encoded += f"s{l}e{str}"
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i in range(len(s)):
            start = i
            while s[i] != "e":
                i += 1
            e = i

            l = int(s[start+1:e])

            decoded.append(s[e+1:e+1+l])
            i += l + 1

        return decoded

