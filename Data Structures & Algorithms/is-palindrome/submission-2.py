class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        c = ''
        for x in s:
            if x.isalpha() or x.isnumeric():
                c += x
        for i in range(len(c)):
            if c[i] != c[len(c)-1-i]:
                return False
        return True
        