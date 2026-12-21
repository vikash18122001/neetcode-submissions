class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map_s1 = {}
        for i in s1:
            map_s1[i] = map_s1.get(i, 0) + 1
        n = len(s2)
        map_s2 = {}
        for i in range(n):
            while i < n and s2[i] in map_s1:
                map_s2[s2[i]] = map_s2.get(s2[i], 0) + 1
                if map_s2 == map_s1:
                    return True
                i += 1
            map_s2 = {}
            len_cnt = 0
        return False



       

        