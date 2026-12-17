class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        res = {}
        n = len(nums)

        for i in range(n):
            diff = target - nums[i]
            if diff in res:
                return [res[diff],i]
            res[nums[i]] = i
        