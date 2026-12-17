class Solution:
    def maxArea(self, height: list[int]) -> int:

        left = 0
        right = len(height) - 1
        ans = 0

        while left < right:

            h = min(height[left],height[right])
            w = right - left
            curr = h * w
            ans = max(curr,ans)

            if height[left] == height[right]:
                right -= 1
                left += 1
            elif height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return ans
            


        