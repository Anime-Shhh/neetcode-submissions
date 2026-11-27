class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxp = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                diff = prices[r] - prices[l]
                maxp = max(maxp, diff)
            else:
                l = r  # you want l to be the smallest point
            r += 1
        return maxp

