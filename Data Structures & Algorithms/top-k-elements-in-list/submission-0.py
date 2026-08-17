class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myDict = dict()
        result = []

        for num in nums:
            if (num not in myDict.keys()):
                myDict[num] = 1
            else:
                myDict[num] = myDict[num] + 1
        print(myDict)

        while k > 0:
            if myDict:
                keyMax = max(myDict, key=myDict.get)
                myDict.pop(keyMax)
                result.append(keyMax)
            k-=1
        return result
