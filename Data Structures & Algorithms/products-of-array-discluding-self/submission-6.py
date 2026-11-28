import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = math.prod(x for x in nums if x != 0)
        amount_of_zeros = nums.count(0)
        res = []
        
        if amount_of_zeros < 2:
            for num in nums:
                if amount_of_zeros == 0:
                    res.append(int(product/num))
                elif amount_of_zeros == 1:
                    if num == 0:
                        res.append(product)
                    else:
                        res.append(0)
        else:
            return [0]*len(nums)
        return res
            