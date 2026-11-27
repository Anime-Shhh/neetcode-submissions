class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = [None] * 5000
        for num in nums:
            if hashmap[num % 5000] == num:
                return True
            else:
                hashmap[num %5000] = num
                print(hashmap[num%5000])

            if hashmap[num%5000] != num:
                print(hashmap[num%5000])
                print("need rehash")
                return False
        return False

