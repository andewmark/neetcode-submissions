class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Check if they are the same length, if not then they're not anagrams
        if (len(s) != len(t)):
             return False

        # Populate the dictionaries
        i=0
        sDict = dict()
        tDict = dict()
        while (i <= len(s)-1):
            if not s[i] in sDict:
                sDict[s[i]] = 1
            else:
                sDict[s[i]] = sDict[s[i]] + 1
            if not t[i] in tDict:
                tDict[t[i]] = 1
            else:
                tDict[t[i]] = tDict[t[i]] + 1
            i+=1
        
        for x in sDict:
            # Check if the key exists in tDict
            if x not in tDict:
                return False
            # Check if tDicts key value is equal to sDicts
            elif tDict[x] != sDict[x]:
                print("Failed on Second Check")
                return False            
        return True