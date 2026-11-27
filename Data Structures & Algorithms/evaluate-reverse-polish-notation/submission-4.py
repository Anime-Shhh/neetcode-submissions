from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "/": lambda a, b: int(a / b),  # LeetCode requires truncation toward 0
            "*": lambda a, b: a * b,
        }
        numstack = []
        for token in tokens:
            if self.is_num(token):   # ✅ use self
                numstack.append(int(token))
            else:
                second, first = numstack.pop(), numstack.pop()
                result = ops[token](first, second)
                numstack.append(result)

        return numstack[-1]   # ✅ last item is the result

    def is_num(self, num: str) -> bool:
        try:
            float(num)
            return True
        except ValueError:
            return False
