class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash = {}
        for str in strs:
            alphas = [0] * 26

            for char in str:
                alphas[ord(char) - ord("a")] += 1

            if tuple(alphas) not in hash:
                hash[tuple(alphas)] = []
            hash[tuple(alphas)].append(str)
        return list(hash.values())
