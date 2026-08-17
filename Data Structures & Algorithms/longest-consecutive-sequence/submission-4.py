class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        myset = set()
        myset.update(nums)
        seqBegList = []
        maxCount = 1
        
        # Default to 0 if empty list
        if len(nums) == 0:
            return 0

        # Find the nums of the beginning of sequences
        for num in nums:
            if num-1 not in myset:
                seqBegList.append(num)
        
        for num in seqBegList:
            exists = True
            count = 1
            while exists:
                if num+1 in myset:
                    count += 1
                    num = num+1
                else:
                    exists = False
            if maxCount < count:
                maxCount = count

        return maxCount
                
