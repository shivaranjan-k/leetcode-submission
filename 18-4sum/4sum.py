class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        res = []
        nums.sort()
        #-2 -1 0 0 1 2

        for i in range(len(nums)-1):
            for j in range(i+1,len(nums)):
                third = j + 1
                forth = len(nums) - 1
                while third < forth:
                    total = nums[i] + nums[j] + nums[third] + nums[forth]
                    if total == target:
                        lst = []
                        lst.append(nums[i])
                        lst.append(nums[j])
                        lst.append(nums[third])
                        lst.append(nums[forth])
                        if lst not in res:
                            res.append(lst)
                        third += 1
                    elif total > target:
                        forth -= 1
                    else:
                        third += 1
        return res

        