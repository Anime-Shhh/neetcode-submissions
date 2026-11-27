class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i, num in enumerate(numbers):
            complement = target - num
            left = 0
            right = len(numbers) - 1
            while left <= right:
                mid = (left + right) // 2
                if numbers[mid] == complement and numbers[mid] != num:
                    return [i + 1, mid + 1]
                elif numbers[mid] < complement:
                    left = mid + 1
                else:
                    right = mid - 1
        return []
        # RETURN INDEX + 1
