class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            list(s)
            r = list(t)
            for i in range(len(s)):
                if s[i] in r:
                    r.remove(s[i])
            if len(r) == 0:
                return True
            else:
                return False
