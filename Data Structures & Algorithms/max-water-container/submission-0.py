class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            left, right = heights[l], heights[r]
            total = min(left, right) * (r - l)
            print
            if total >= max:
                max = total

            if left <= right:
                l += 1
            else:
                r -= 1
        return max
