class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        h1 = set()
        for num in nums:
            if num in h1:
                return True
            h1.add(num)
        return False