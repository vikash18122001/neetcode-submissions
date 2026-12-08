class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        ans = set()
        # print(sorted_freq)
        cnt = 0
        for key, val in sorted_freq.items():
            cnt += 1
            if cnt <= k:
                ans.add(key)
            else:
                break
        return list(ans)

        