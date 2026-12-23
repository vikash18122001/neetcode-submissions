
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        import heapq

        heap = []
        n = len(nums)

        for i in range(k):
            heapq.heappush(heap, (-nums[i], i))

        ans = [-heap[0][0]]

        l = 1
        r = k

        while r < n:
            heapq.heappush(heap, (-nums[r], r))

            while heap and heap[0][1] < l:
                heapq.heappop(heap)

            top = -heap[0][0]
            ans.append(top)

            r += 1
            l += 1

        return ans
