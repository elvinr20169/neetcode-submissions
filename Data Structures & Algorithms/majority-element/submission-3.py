class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        res, count = 0, 0
        #Boyer Moore
        for n in nums:
            if count == 0:
                res = n
            count += (1 if n == res else -1)
            res = (n if count < 0 else res)
        
        return res
            
