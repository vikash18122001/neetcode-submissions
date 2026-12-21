class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map_s1 = {}
        for i in s1:
            map_s1[i] = map_s1.get(i, 0) + 1
        n = len(s2)
        r = len(s1)
        for i in range(n-r+1):
            temp = map_s1.copy()
            for j in range(i, i+r):
                if s2[j] not in temp:
                    break
                else:
                    temp[s2[j]] -= 1
                    if temp[s2[j]] == 0:
                        del temp[s2[j]]
            if temp == {}:
                return True
        return False



       

        