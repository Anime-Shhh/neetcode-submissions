from typing import List, final


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before = [0] * len(nums)
        after = [0] * len(nums)
        final_list = [0] * len(nums)

        for i, num in enumerate(nums):
            if i == 0:
                before[i] = num
                continue
            before[i] = num * before[i - 1]

        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                after[i] = nums[i]
                continue
            after[i] = nums[i] * after[i + 1]

        print(f"Before: {before}")
        print(f"After: {after}")

        for i in range(len(final_list)):
            if i == 0:
                final_list[i] = after[i + 1]
            elif i == len(final_list) - 1:
                final_list[i] = before[i - 1]
            else:
                final_list[i] = before[i - 1] * after[i + 1]

        return final_list
