class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        res = []
        hasZero = False
        zeroCount = 0

        for n in nums:
            if n != 0:
                product *= n
            else:
                hasZero = True
                zeroCount += 1
            
        if zeroCount > 1: return [0] * len(nums)
    
        for n in nums:
            if n == 0:
                res.append(product)
            elif (n != 0 and not hasZero):
                res.append(int(product/n))
            else:
                res.append(0)

        return res
