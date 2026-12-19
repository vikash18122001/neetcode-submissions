class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map_dict = {}
        n = len(s)
        ans = 0
        l = 0
        for i in range(n):
            if map_dict.get(s[i]) is not None:
                ans = max(ans, i-l)
                new_l = map_dict[s[i]] + 1
                for j in range(l, new_l):
                    del map_dict[s[j]]
                l = new_l
                map_dict[s[i]] = i
            else:
                map_dict[s[i]] = i
                ans = max(ans, i-l+1)
        return ans

        


            
        