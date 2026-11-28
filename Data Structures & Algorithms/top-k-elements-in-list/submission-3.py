class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # First populate a hashmap with the anount of times a number shows up

        # Afterwards get the top k frequent by using a while loop and retrieving the max value, remove that item from the dictionary, and subtrack one from k adding that value to the resul array

        seen = {}
        res = []
        i = 0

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
            
            

