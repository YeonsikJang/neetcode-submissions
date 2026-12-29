class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        answer = -1

        while left <= right:
            time = 0
            mid = (left + right)//2
           

            for pile in piles:
                time += (pile + mid - 1) // mid
            
            if time <= h:
                answer = mid
                right = mid - 1

            else:
                left = mid + 1 
            
        return answer

        