class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        s = 0
        result = []

        for i in range(len(nums)):
            second = i + 1
            last = len(nums) - 1
            while second < last:
                s = nums[i] + nums[second] + nums[last]
                if s == 0:
                    lst = []
                    lst.append(nums[i])
                    lst.append(nums[second])
                    lst.append(nums[last])
                    if lst not in result:
                        result.append(lst)
                    second += 1
                elif s > 0:
                    last -= 1
                else:
                    second += 1
        return result       

        