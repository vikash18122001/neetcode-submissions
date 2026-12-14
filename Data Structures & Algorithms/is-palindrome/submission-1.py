class Solution:
    def isPalindrome(self, s: str) -> bool:
        alp_string = ""
        for i in s:
            if i.isalnum():
                alp_string += i
        n = len(alp_string)
        l = int(n/2)
        for i in range(l):
            print(l, i)
            if alp_string[i].lower()!= alp_string[n-i-1].lower():
                return False


        return True
        