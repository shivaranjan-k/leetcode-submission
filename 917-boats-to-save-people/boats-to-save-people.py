class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
        people.sort()
        res = 0

        left,right = 0,len(people) - 1

        while left <= right:
            res += 1
            if people[left] + people[right] <= limit:
                left += 1
            right -= 1
        return res
        