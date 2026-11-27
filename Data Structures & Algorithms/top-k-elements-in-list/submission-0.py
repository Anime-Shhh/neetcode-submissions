class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        for num in nums:
            hash[num] = 1 + hash.get(num, 0)

        occur = [[] for _ in range(len(nums) + 1)]
        for key, v in hash.items():
            occur[v].append(key)

        finallist = []
        for i in range(len(occur) - 1, 0, -1):
            for n in occur[i]:
                finallist.append(n)
                if len(finallist) == k:
                    return finallist
