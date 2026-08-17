class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers)-1

        while l < r:
            print([l,r])
            lrSum = numbers[l] + numbers[r]
            if target == lrSum:
                return [l+1,r+1]
            elif target < lrSum:
                r-=1
            else:
                l+=1
        return [l,r]