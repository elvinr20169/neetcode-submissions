class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = {0 : 1}
        curSum = 0
        res = 0
        
        for num in nums:
            curSum += num
            diff = curSum - k

            res += prefixSums.get(diff, 0) #gets you frequency while adding res itself
            prefixSums[curSum] = prefixSums.get(curSum, 0) + 1 
            #adds +1 everytime a key(prefix sum) is accessed
            
        return res

