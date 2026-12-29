class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            sell = prices[i]
            # setting buy for 1 w/ no compare and compare @ i > 1
            if i == 1:
                buy = prices[i - 1]
            if i > 1 and prices[i - 1] < buy:
                buy = prices[i - 1]

            if sell > buy:
                profitTemp = sell - buy
                if profitTemp > profit:
                    profit = profitTemp
        
        
        
        return profit

        