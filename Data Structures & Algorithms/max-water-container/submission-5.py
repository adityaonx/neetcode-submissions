class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea=0
        i=0
        j=len(heights)-1
        while i<j:
            maxArea=max(maxArea,min(heights[i],heights[j])*(j-i))
            if heights[i]<heights[j]:
                i+=1
            elif heights[i]>heights[j]:
                j-=1
            else:
                i+=1
                j-=1
        return maxArea

