class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        res = []
        i = 0

        if k==len(nums):
            return sorted(nums)

        for num in nums:
            if num in seen:
                seen[num]+=1
            else:
                seen[num]=1
            
        while i < k:
            curr_max = max(seen, key=seen.get)
            res.append(curr_max)
            seen.pop(curr_max)
            i+=1
        return res
            
            

