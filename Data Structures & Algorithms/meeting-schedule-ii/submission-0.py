"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:


        start = []
        end  = []

        for interval in intervals:

            start.append(interval.start)
            end.append(interval.end)

        start.sort()
        end.sort()

        s = 0
        e = 0
        count = 0
        result = 0


        n = len(start)

        while s < n:
            if start[s] < end[e]:
                s += 1
                count += 1
            else:
                e += 1
                count -= 1
            result = max(count, result)

        return result

            






        