class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = {}
        res = []
        diff = 0
        for i, v in enumerate(nums):
            diff = target - v
            if diff in h:
                res.append(h[diff])
                res.append(i)
            else:
                h[v] = i
        return res