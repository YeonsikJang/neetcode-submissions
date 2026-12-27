class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        start_nums = []
        for num in nums_set: # O(n)
            if num-1 not in nums_set:
                start_nums.append(num)
        print(start_nums)
        max_seq = 0       
        for num in start_nums:
            current_seq = 0
            while True:    
                if num+current_seq in nums_set:
                    current_seq += 1
                else:
                    break
            if max_seq < current_seq:
                max_seq = current_seq       
        return max_seq



        