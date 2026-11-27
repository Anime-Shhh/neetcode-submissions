class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        result = []

        def tree_filter(open, close):
            if open == close == n:
                result.append("".join(stack))

            if open < n:
                stack.append("(")
                tree_filter(open + 1, close)
                stack.pop()

            if close < open:
                stack.append(")")
                tree_filter(open, close + 1)
                stack.pop()

        tree_filter(0, 0)
        return result
