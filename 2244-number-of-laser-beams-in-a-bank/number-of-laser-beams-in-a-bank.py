class Solution(object):
    def numberOfBeams(self, bank):
        prev = 0
        ans = 0
        for n in bank:
            l = n.count("1")
            if(l > 0):
                ans += prev*l
                prev = l
        return ans