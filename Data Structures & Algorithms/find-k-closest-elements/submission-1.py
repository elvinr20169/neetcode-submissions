class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        #sliding window + binary search
        l, r = 0, len(arr) - k

        while l < r:
            m = (l + r) // 2
            if x - arr[m] > arr[m + k] - x: # arr[m + k] is the value comparison outside the window
                # you kind of assume :
                # arr[m] | where is x ? |arr[m + k]
                l = m + 1 # moving the window right
            else:
                r = m # moving the window left 
        
        return arr[l : l + k] # returning the window which beats the other window
                              # with binary search

                              # m is always to the left of the window apparently



        # note that normal binary search do l = mid + 1 & r = mid - 1
        # this binary search does l = mid + 1 or r = mid
        # still doing binary search but instead of comparing target with mid
        # comparison is done with target with leftmost element & rightmost + 1 element
