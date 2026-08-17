class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        myDict = defaultdict(list)

        for s in strs:
            sortedWord = "".join(sorted(s))
            myDict[sortedWord].append(s)

        return myDict.values()