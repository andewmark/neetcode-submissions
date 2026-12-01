class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(numbers)):
            curr = target - numbers[i]
            if curr in seen:
                return [seen[curr] + 1, i + 1]
            seen[numbers[i]] = i