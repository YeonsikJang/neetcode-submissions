class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # anigram -> [act], pots vs act X [act],[pots]
        dic = {}
        for word in strs:
            count = [0] * 26
            for c in word: # O(k)
                count[ord(c) - ord('a')] += 1
            key = tuple(count)
            dic.setdefault(key, []).append(word)
        return list(dic.values())