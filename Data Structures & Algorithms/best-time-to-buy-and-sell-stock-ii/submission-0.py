class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buy = 0

        for i in range(1, len(prices)):
            
            if prices[buy] < prices[i]:
                profit += prices[i] - prices[buy]
            buy = i
        
        return profit