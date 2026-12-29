class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        maxP = 0
        
        while r <= len(prices) - 1:
            if prices[r] > prices[l] and prices[r] - prices[l] > maxP:

                maxP = prices[r] - prices[l]
            if prices[r] < prices[l]: # cheaper price at l 
                l = r # l does not actually stay as r because r 
                      # is incremented after the else
                      # in short : l basically tries to steal the  min
                      # dynamic sliding window
            
            r += 1
        
        
        
        return maxP

        