class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        min_diff = float("inf")
        ans=0
        for i in range(len(nums)):
            second = i + 1
            last = len(nums) - 1
            while second < last:
                total = nums[i] + nums[second] + nums[last]
                diff = abs(target - total)
                if diff<min_diff:
                    ans=total
                    min_diff=diff  
                if total > target:
                    last -= 1
                else:
                    second += 1

        return ans


        