
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        map_t = {}
        for ch in t:
            map_t[ch] = map_t.get(ch, 0) + 1

        map_s = {}
        need = len(map_t)
        have = 0

        l = 0
        min_len = float("inf")
        ans = ""

        for r in range(len(s)):
            ch = s[r]
            map_s[ch] = map_s.get(ch, 0) + 1

            if ch in map_t and map_s[ch] == map_t[ch]:
                have += 1

            while have == need:
                window_len = r - l + 1

                if window_len < min_len:
                    min_len = window_len
                    ans = s[l:r + 1]

                left_ch = s[l]
                map_s[left_ch] -= 1

                if left_ch in map_t and map_s[left_ch] < map_t[left_ch]:
                    have -= 1

                l += 1

        return ans
