class Solution:
    def isPalindrome(self, s: str) -> bool:
        print(s)
        # O(n)
        s.replace(" ", "")
        # O(n)
        s = "".join(c for c in s if c.isalpha() or c.isnumeric())
        print(s)
        # O(n)
        s = s.lower()
        # O(n)
        print(s)
        for i in range(len(s)):
            sub = i * -1 - 1
            if s[i] != s[len(s) + sub]:
                return False
        return True
