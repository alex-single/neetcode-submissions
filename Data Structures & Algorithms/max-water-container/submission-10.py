class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        top = 0 
        while l < r:
            area = (r - l) * min(heights[l],heights[r])
            top = max(top,area)
            if heights[l] >= heights[r]:
                r -= 1
            elif heights[r] > heights[l]:
                l += 1
        return top