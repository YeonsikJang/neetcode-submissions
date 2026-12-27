class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        left = [1] * n
        for i in range(1,n):
            left[i] = left[i-1] * nums[i-1]
        output[n-1] = left[n-1]
        right = 1
        for i in range(n-1,-1,-1):
            output[i] = left[i] * right
            right *= nums[i]
        return output



        