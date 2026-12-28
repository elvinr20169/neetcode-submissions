class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maximum = 0

        i, j = 0, len(heights) - 1

        while i < j:
            area = (j - i) * min(heights[i], heights[j]) # constant time min function O(k)
            maximum = max(maximum, area)
            if heights[i] > heights[j]: # if you do not move the smaller height the the actual height would be fixed !
                j -= 1
            else:
                i += 1
        
        return maximum
        