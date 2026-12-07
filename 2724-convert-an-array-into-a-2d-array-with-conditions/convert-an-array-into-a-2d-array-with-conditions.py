class Solution(object):
    def findMatrix(self, nums):

        result = []

        for num in nums:
            placed = False

            for row in result:
                if num not in row:
                    row.append(num)
                    placed = True
                    break
            
            if not placed:
                result.append([num])
        return result
        