class Solution:
    def maxArea(self, heights: List[int]) -> int:
        firstindex = 0
        lastindex = len(heights) - 1
        maxwater = float('-inf')
        while (lastindex > firstindex):
            currentArea = (lastindex - firstindex) * min(heights[firstindex], heights[lastindex])
            if currentArea > maxwater:
                maxwater = currentArea
            
            if heights[firstindex] >= heights[lastindex]:
                lastindex -= 1
            else:
                firstindex += 1

        return maxwater