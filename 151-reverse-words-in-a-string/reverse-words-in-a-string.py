class Solution:
    def reverseWords(self, s: str) -> str:
        arr = s.split()
        arr = arr[::-1]
        st = ""
        for i in range(len(arr)):
            st += arr[i]
            if i != len(arr) - 1:
                st += " "
        return st

        