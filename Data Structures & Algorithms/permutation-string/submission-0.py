class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        count = {}
        count2 = {}
        for i in range(len(s1)):
            count[s1[i]] = count.get(s1[i],0) + 1
            count2[s2[i]] = count2.get(s2[i],0) + 1
        left = 0
        for right in range(len(s1)-1, len(s2)):
            if count == count2: return True
            else:
                count2[s2[left]] -= 1
                if count2[s2[left]] == 0: del count2[s2[left]]
                left += 1
                if right+1 < len(s2):
                    count2[s2[right+1]] = count2.get(s2[right+1],0) + 1
        return False