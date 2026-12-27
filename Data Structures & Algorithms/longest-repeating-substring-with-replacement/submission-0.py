class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        best = 0
        count = {}
        for right in range(len(s)):
            count[s[right]] = count.get(s[right],0) + 1
            mode = max(count.values())
            while right - left + 1 - mode > k:
                count[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
