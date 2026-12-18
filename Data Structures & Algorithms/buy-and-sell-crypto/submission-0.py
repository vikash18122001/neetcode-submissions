class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        diff_p = [[0, 0] for  i in range(n)]
        min_left = 101
        max_right = 0
        for i in range(n):
            min_left = min(min_left, prices[i])
            diff_p[i][0] = min_left
            max_right = max(max_right, prices[n-i-1])
            diff_p[n-i-1][1] = max_right

        profit = 0
        for i in range(n):
            profit = max(profit, diff_p[i][1]-diff_p[i][0])
        return profit if profit > 0 else 0



        