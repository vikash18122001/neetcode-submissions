class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n-1
        ans = 0
        while i<j:
            min_h = min(heights[i], heights[j])
            amount = min_h*(j-i)
            ans = max(ans, amount)
            if heights[i] > heights[j]:
                j-= 1
            elif heights[i] < heights[j]:
                i += 1
            else:
                i+= 1
                j -= 1
        return ans
        