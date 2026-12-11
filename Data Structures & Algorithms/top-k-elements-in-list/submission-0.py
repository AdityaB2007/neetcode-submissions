class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        pairs = []
        res = []

        for num in nums:
            if num not in m:
                m[num] = 1
            else:
                m[num] += 1
        for num, count in m.items():
            pairs.append([count, num])

        sorted(pairs, reverse=True)
        for i in range(k):
            res.append(pairs[i][1])
        return res