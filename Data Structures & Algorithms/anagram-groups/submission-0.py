class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        str_map = {}
        for i in strs:
            arr = "".join(sorted(i))
            str_map[arr] = str_map.get(arr, []) + [i]
        ans = []
        for key, val in str_map.items():
            ans.append(val)
        return ans

        