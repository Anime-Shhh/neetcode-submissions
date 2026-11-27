class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            cts = {}
            ctt = {}

            for i in range(len(s)):
                cts[s[i]] = cts.get(s[i], 0) + 1
                ctt[t[i]] = ctt.get(t[i], 0) + 1

            return True if cts == ctt else False
