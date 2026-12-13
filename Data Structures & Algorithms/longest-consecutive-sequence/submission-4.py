class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        ans = 0
        for i in nums:
            if i-1 not in nums_set:
                temp = i
                temp_ans = 0
                while temp in nums_set:
                    temp_ans += 1
                    temp +=1
                ans = max(ans, temp_ans)
        return ans







        