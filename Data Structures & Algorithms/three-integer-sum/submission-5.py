class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        sorted_nums = sorted(nums)
        ans = []
        for k in range(0, n-1):
            if k > 0 and sorted_nums[k] == sorted_nums[k-1]:
                continue
            i = k+1
            j = n-1
            while i < j:
                if sorted_nums[i] + sorted_nums[j] + sorted_nums[k] == 0:
                    
                    ans.append([sorted_nums[k] , sorted_nums[i] , sorted_nums[j]])
                    while i<j and sorted_nums[i+1] == sorted_nums[i]:
                        i += 1
                    while j>i and sorted_nums[j-1] == sorted_nums[j]:
                        j -= 1
                    i += 1
                    j -= 1
                elif sorted_nums[i] + sorted_nums[j] + sorted_nums[k] < 0:
                    i += 1
                else:
                    j -= 1
        return ans
                    
        