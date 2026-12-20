class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        freq = {}
        ans = 0
        max_freq = 0
        l = 0
        for i in range(n):
            freq[s[i]] = freq.get(s[i], 0) + 1
            max_freq = max(max_freq, freq[s[i]])
            window = i -l + 1
            while window - max_freq > k:
                freq[s[l]] -= 1
                l += 1
                window -= 1
            ans = max(ans, window)
                
        return ans





            
            

            



        