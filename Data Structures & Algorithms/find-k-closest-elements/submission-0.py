class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        #sliding window + binary search
        l, r = 0, len(arr) - k

        while l < r:
            m = (l + r) // 2
            if x - arr[m] > arr[m + k] - x: # arr[m + k] is the value comparison outside the window
                l = m + 1
            else:
                r = m
        
        return arr[l : l + k]
