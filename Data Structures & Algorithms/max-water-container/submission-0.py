class Solution:
    def maxArea(self, heights: List[int]) -> int:
        f = 0
        b = len(heights) - 1
        maxWater = 0


        while f < b:
            # Get Heights
            hightF = heights[f]
            hightB = heights[b]
            # Find the min height bar
            if hightF < hightB:
                # Figure out if current max is less than overall
                currWater = self.getArea(hightF,f,b)
                if maxWater < currWater:
                    maxWater = currWater
                f += 1
            else:
                currWater = self.getArea(hightB,f,b)
                if maxWater < currWater:
                    maxWater = currWater
                b -= 1
                
        return maxWater
    
    def getArea(self, minH: int, f, b) -> int:
        result = ((b-f)*minH)
        return result