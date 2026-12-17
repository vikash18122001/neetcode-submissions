class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_max = 0
        right_max = 0
        diff_h = [[-1, -1] for j in range(n)]
        for i in range(n):
            left_max = max(left_max, height[i])
            right_max = max(right_max, height[n-i-1])
            diff_h[i][0] = left_max
            diff_h[n-i-1][1] = right_max
        ans = 0
        for i in range(n):
            ans += abs(min(diff_h[i][0], diff_h[i][1]) - height[i])
        return ans





        