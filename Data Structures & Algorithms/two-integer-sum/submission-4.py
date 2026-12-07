
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        arr = [(nums[i], i) for i in range(len(nums))]
        arr.sort()

        start = 0
        end = len(arr) - 1

        while start < end:

            first = arr[start][0]
            second = arr[end][0]

            sum_ = first + second

            if sum_ == target:
                if arr[start][1] < arr[end][1]:
                    return [arr[start][1], arr[end][1]]
                return [arr[end][1], arr[start][1]]

            elif sum_ > target:
                end -= 1

            else:
                start += 1

        return []
