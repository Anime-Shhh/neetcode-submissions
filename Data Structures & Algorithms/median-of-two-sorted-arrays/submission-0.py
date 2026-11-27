class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums1.extend(nums2)
        nums1.sort()
        if len(nums1) % 2 == 0:
            left = nums1[len(nums1) // 2 - 1]
            right = nums1[len(nums1) // 2]
            return (left + right) / 2
        else:
            return nums1[len(nums1) // 2]
