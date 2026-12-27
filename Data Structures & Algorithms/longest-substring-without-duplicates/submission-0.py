class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        left = 0
        box = set()
        for right in range(len(s)):
            if s[right] not in box:
                box.add(s[right])
            else:
                while s[right] in box:
                    box.remove(s[left])
                    left += 1
                box.add(s[right])
            res = max(res, len(box))
        return res
        