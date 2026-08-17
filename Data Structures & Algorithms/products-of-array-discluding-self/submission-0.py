class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        length = len(nums)
        temp = 1
        j = 0
        i = 0

        while i < length:
            while j < length:
                if (i != j):
                    temp *= nums[j]
                j += 1
            result.append(temp)
            i += 1
            j = 0
            temp = 1
            
            
        return result