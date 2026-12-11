class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        for idx, num in enumerate(nums):
            if target - num in m:
                return [m[target - num], idx]
            else:
                m[num] = idx