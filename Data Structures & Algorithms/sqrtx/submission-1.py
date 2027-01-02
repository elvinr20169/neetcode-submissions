class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 0, x
        res = 0

        while l <= r:
            m = (l + r) // 2
            if m * m == x:
                return m
            elif m * m > x:
                r = m - 1
            else:
                res = m # best candidate return which is lower than the actual target square the better because x is must be "rounded down"
                l = m + 1
                
            
        return res
        