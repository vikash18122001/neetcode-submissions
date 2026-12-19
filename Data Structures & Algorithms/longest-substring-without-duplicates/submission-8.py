class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map_dict = {}
        n = len(s)
        ans = 0
        l = 0
        for i in range(n):
            if map_dict.get(s[i]) is not None and map_dict.get(s[i]) >= l:
                l = map_dict[s[i]] + 1
                map_dict[s[i]] = i
            else:
                map_dict[s[i]] = i
            ans = max(ans, i-l + 1)
        return ans

        


            
        