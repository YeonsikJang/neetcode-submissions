class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            dic[num] = dic.get(num,0) + 1
            # {1:1, 2:2, 3:3}
        # print(dic)
        buckets = [[] for _ in range(len(nums)+1)]
        # [[],[1],[2],[3]]
        # print(buckets)
        for num in dic:
            # print(num)
            buckets[dic[num]].append(num)
        # print(buckets)

        output = []
        for bucket in reversed(buckets):
            for num in bucket:
                output.append(num)
                if len(output) == k:
                    return output
        return output






