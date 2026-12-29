class Solution:
    def trap(self, height: List[int]) -> int:
        prefixmax, sufmax = [], [0] * len(height) # pre fill list for filling the last element
        max1 = max2 = 0
        
        area = 0

        for i in range(len(height)):
            if i == 0:
                prefixmax.append(0)
                continue
            if i > 0 and height[i - 1] > max1:
                max1 = height[i - 1]
            
            prefixmax.append(max1)

        for i in range(len(height) - 1, -1, -1): # loop is travelling backwards already
            if i == len(height) - 1:
                sufmax[i] = max2
                continue
            if i < len(height) - 1 and height[i + 1] > max2:
                max2 = height[i + 1]
            
            sufmax[i] = max2

        for i in range(len(height)):
            area += max(0, (min(prefixmax[i], sufmax[i]) - height[i])) # max is for avoiding negative water height

        return area

        

        