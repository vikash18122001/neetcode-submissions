class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map_dict = {}
        n = len(s)
        ans = 0
        l = 0
        for i in range(n):
            el = map_dict.get(s[i])
            if el is not None and el >= l:
                l = map_dict[s[i]] + 1
                map_dict[s[i]] = i
            else:
                map_dict[s[i]] = i
            ans = max(ans, i-l + 1)
        return ans

        


            
        