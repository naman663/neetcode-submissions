class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort by first value in asc
        intervals.sort(key = lambda points: points[0])

        merged = [intervals[0]]

        for i in range(1, len(intervals)):
            # overlap condition
            if merged[-1][1] >= intervals[i][0]:
                merged[-1][1] = max(merged[-1][1], intervals[i][1])
            else:
                merged.append(intervals[i])
        
        return merged