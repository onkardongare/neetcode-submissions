class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        op = 0
        for i in range(len(prices)-1):
            ot = max(prices[i+1:]) - prices[i]
            if ot > op:
                op = ot
        return op