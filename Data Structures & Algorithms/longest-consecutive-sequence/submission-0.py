class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        no_repeats = set(nums)
        longest = 0
        length = 0
        for num in no_repeats:
            length = 1
            if (num - 1) not in no_repeats:
                while (num + length) in no_repeats:
                    length += 1
            if length > longest:
                longest = length
        return max(longest, length)
