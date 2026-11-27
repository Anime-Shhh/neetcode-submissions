class Solution:
    def isValid(self, s: str) -> bool:
        matches = {"(": ")", "{": "}", "[": "]"}
        stack = []
        for c in s:
            if c in matches:
                stack.append(c)
            else:
                if stack:
                    if matches[stack[len(stack) - 1]] == c:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        return True if len(stack) == 0 else False
