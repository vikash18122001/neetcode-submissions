class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        min_left = 101
        profit = 0
        for i in range(n):
            min_left = min(min_left, prices[i])
            profit = max(profit, prices[i]-min_left)
        return profit






        