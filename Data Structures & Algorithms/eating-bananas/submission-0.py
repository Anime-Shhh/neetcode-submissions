import math


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()

        left = 1
        right = max(piles)

        best = right
        while left <= right:
            mid = (left + right) // 2

            hours = 0
            for p in piles:
                hours += math.ceil((p / mid))

            if hours <= h:
                best = mid
                right = mid - 1
            else:
                left = mid + 1

        return best
