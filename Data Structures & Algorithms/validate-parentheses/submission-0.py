class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')':'(','}':'{',']':'['}
        res = []
        for i in range(len(s)):
            if s[i] in brackets and len(res)>0:
                if res[-1] == brackets[s[i]]:
                    res.pop()
                else:
                    return False
            else:
                res.append(s[i])
        return len(res) == 0


        