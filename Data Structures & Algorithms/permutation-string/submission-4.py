class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map_s1 = {}
        map_s2 = {}
        if len(s1) > len(s2):
            return False
        for i in range(len(s1)):
            map_s1[s1[i]] = map_s1.get(s1[i], 0) + 1
            map_s2[s2[i]] = map_s2.get(s2[i], 0) + 1
        if map_s1 == map_s2:
            return True

        l = 0
        n = len(s2)
        r = len(s1)
        while r<n:
            map_s2[s2[l]] -= 1
            if map_s2[s2[l]] == 0:
                del map_s2[s2[l]]
            map_s2[s2[r]] = map_s2.get(s2[r], 0) + 1
            l+=1
            r+=1
            if map_s1 == map_s2:
                return True
        return False



       

        