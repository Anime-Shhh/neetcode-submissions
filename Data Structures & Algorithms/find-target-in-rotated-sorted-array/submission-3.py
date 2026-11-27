class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            print(f"left {left}, right {right}")
            index = (left + right) // 2
            mid = nums[index]
            print(mid)

            if mid == target:
                return index
            elif nums[left] <= mid:
                if nums[left] <= target < mid:
                    right = index - 1
                    print("going left")
                else:
                    left = index + 1
                    print("going right")
            else:
                if mid <= target <= nums[right]:
                    left = index + 1
                    print("going right")
                else:
                    right = index - 1
                    print("going left")
        return -1
