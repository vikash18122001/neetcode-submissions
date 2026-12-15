class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        sorted_nums = sorted(nums)
        ans = []
        for k in range(0, n-1):
            i = k+1
            j = n-1
            while i < j:
                if sorted_nums[i] + sorted_nums[j] + sorted_nums[k] == 0:
                    si = [k, i, j]
                    temp_ans = [sorted_nums[si[0]] , sorted_nums[si[1]] , sorted_nums[si[2]]]
                    if temp_ans not in ans:
                        ans.append(temp_ans)
                    i += 1
                    j -= 1
                elif sorted_nums[i] + sorted_nums[j] + sorted_nums[k] < 0:
                    i += 1
                else:
                    j -= 1
        return ans
                    
        