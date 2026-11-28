class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for i in range(len(strs)):
            if "".join(sorted(strs[i])) in groups:
                groups["".join(sorted(strs[i]))].append(strs[i])
            else:
                groups["".join(sorted(strs[i]))] = [strs[i]]
            
        return list(groups.values())
