class Solution(object):
    def maxWater(self,heigths):
        left=0
        right=len(heights)-1
        maxarea=0
        while left<right:
            width=right-left
            height=min(heights[left],heigths[right])
            area=width*height
            maxarea=max(maxarea,area)

            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
        return maxarea        


heights=[1,8,6,2,5,4,8,3,7]
s=Solution()
print(s.maxWater(heights))