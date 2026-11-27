from typing import final


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        found = set()
        final_list = []
        for i in range(1, len(nums)):
            curr = nums[i]
            j = i - 1  # making a pointer to the number before

            while j >= 0 and nums[j] > curr:
                nums[j + 1] = nums[j]
                j -= 1
            nums[j + 1] = curr

        # ^^^^^^this gives the sorted array of nums

        for i, num in enumerate(nums):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                if (nums[left] + nums[right] + num) == 0:
                    if (nums[left], nums[right], num) not in found:
                        found.add((nums[left], nums[right], num))
                        final_list.append([nums[left], nums[right], num])
                    left += 1
                elif (nums[left] + nums[right] + num) < 0:
                    left += 1
                else:
                    right -= 1
        return final_list
