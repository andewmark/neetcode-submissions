class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Checks lengths first
        if len(s) != len(t):
            return False
        
        # Declare new hashmaps for both 
        sMap = {}
        tMap = {}

        # Fill in maps
        for i in range(len(s)):
            if s[i] in sMap:
                sMap[s[i]] +=1
            else:
                sMap[s[i]] = 1
            if t[i] in tMap:
                tMap[t[i]] +=1
            else:
                tMap[t[i]] = 1
        
        # Check length of dictionaries
        if len(sMap) != len(tMap):
            return False
        
        for key, value in sMap.items():
            if key not in tMap or value != tMap[key]:
                return False
        
        return True