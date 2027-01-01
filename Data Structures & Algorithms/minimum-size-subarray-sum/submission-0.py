class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        l = 0
        tot = 0
        res = 0
        k = 0
        for r in range(len(nums)):
            tot += nums[r]
            while tot >= target:

                if k == 0:
                    res = r - l + 1
                else: 
                    res = min(res, r - l + 1)
                k += 1


                tot -= nums[l] 
                l += 1 # update index @ the end
                
                      
        return res
        