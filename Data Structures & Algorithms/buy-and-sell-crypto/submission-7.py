class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lp = prices[0]
        profit = 0
        for i in range(len(prices)):
            lp = min(lp,prices[i])
            profit = max(profit,prices[i]-lp)
        return profit
