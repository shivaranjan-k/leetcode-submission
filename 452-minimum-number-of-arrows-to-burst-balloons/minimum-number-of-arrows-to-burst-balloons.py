class Solution(object):
    def findMinArrowShots(self, points):
        
        points.sort(key = lambda x:x[1])

        arrow = 1
        end = points[0][1]

        for i in range(len(points)):

            if end < points[i][0]:
                arrow += 1
                end = points[i][1]

        return arrow
