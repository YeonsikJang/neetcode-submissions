class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights)-1
        max_S = 0
        while left < right:
            h_left = heights[left]
            h_right = heights[right]
            S = min(h_left, h_right) * (right-left)
            if S > max_S: max_S = S
            if h_left < h_right:
                left += 1
            else:
                right -= 1
        return max_S

        