class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxVolume = 0

        while r != l:
            width = r - l
            if (min(heights[l], heights[r]) * width) > maxVolume:
                maxVolume = (min(heights[l], heights[r]) * (r - l))
            elif heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
            
        return maxVolume