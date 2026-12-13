class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = sorted(nums)
        ans = 0
        temp_ans = 1
        if len(nums) == 0:
            return 0
        for i in range(1, len(sorted_nums)):
            
            if sorted_nums[i] == sorted_nums[i-1]:
                continue
            if sorted_nums[i] != sorted_nums[i-1] + 1:
                ans = max(ans, temp_ans)
                temp_ans = 1
            else:
                temp_ans += 1
        return max(ans, temp_ans)






        