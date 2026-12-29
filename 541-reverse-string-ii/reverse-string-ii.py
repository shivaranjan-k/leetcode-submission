class Solution:
    def reverseStr(self, s: str, k: int) -> str:

        
        s_list = list(s)

        for i in range(0,len(s),2*k):
            start = i
            end = min(k + i - 1,len(s) - 1)
            while start < end:
                s_list[start],s_list[end] = s_list[end],s_list[start]
                start += 1
                end -= 1
           
        return "".join(s_list)

        