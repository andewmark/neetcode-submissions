class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myDict = dict()
        result = []

        for word in strs:
            sortedWord = sorted(word)
            sortedWord = "".join(sortedWord)

            if sortedWord not in myDict.keys():
                myDict[sortedWord] = [word]
            else:
                myDict[sortedWord].append(word)
        
        for value in myDict.values():
            result.append(value)

        return result