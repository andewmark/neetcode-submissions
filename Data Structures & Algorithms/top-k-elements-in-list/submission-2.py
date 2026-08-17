class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countDict = {}
        result = []

        for i in nums:
            countDict[i] = 1 + countDict.get(i, 0)

        while k > 0:
            for key, value in countDict.items():
                max_value = max(countDict.values())
                if max_value == countDict[key]:
                    k -= 1
                    result.append(key)
                    countDict.pop(key)
                    break
        
        return result