class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        result = 0

        while left < right:
            distance = right-left
            height = min(heights[left], heights[right])

            if distance*height > result:
                result = distance*height
            
            if height == heights[left]:
                left+=1
            else:
                right-=1
        return result