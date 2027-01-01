class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        #sliding window + binary search
        l, r = 0, len(arr) - 1

        while r - l >= k:
            if abs(x - arr[l]) > abs(x - arr[r]):
                l += 1
            elif abs(x - arr[l]) < abs(x - arr[r]):
                r -= 1
            else:
                r -= 1
        
        return arr[l : r + 1]
            

        




