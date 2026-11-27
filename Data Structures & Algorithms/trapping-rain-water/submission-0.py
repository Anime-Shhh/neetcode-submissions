class Solution:
    def trap(self, height: List[int]) -> int:
        leftMax = 0
        left_largest = [0] * len(height)
        for i in range(len(height)):
            h = height[i]
            left_largest[i] = leftMax
            if leftMax < h:
                leftMax = h

        rightMax = 0
        right_largest = [0] * len(height)
        for i in range(len(height) - 1, -1, -1):
            h = height[i]
            right_largest[i] = rightMax
            if rightMax < h:
                rightMax = h

        total = 0
        for i, h in enumerate(height):
            left_high = left_largest[i]
            right_high = right_largest[i]

            water = min(left_high, right_high) - h
            water = 0 if water < 0 else water

            print(water)
            total += water

        return total
