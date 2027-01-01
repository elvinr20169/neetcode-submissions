class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        tot, l = 0, 0
        
        res = float("inf")
        
        for r in range(len(nums)):
            tot += nums[r]
            while tot >= target:

                # update length first of sliding window
                res = min(res, r - l + 1)
                tot -= nums[l] 
                l += 1 # update index @ the end
                
                      
        return 0 if res == float("inf") else res
        