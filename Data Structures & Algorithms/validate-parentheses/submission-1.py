class Solution:
    def isValid(self, s: str) -> bool:

        # for every close bracket there should be an open bracket of same type if  not then false
        # at last my brackets map must empty to satisfy that condition

        stack = []
        bc_map = {")": "(", "}": "{", "]": "["}
        for ch in s:
            if ch in bc_map:
                if not stack:
                    return False
                top = stack.pop()
                if top != bc_map[ch]:
                    return False
            else:
                stack.append(ch)
        return True if not stack else False


        