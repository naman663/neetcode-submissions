class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        stack = [] # pair of temp and index
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            # if higher temp, pop from stack
            while stack and t > stack[-1][0]:
                stackTemp, stackIndex = stack.pop()
                res[stackIndex] = i - stackIndex

            # append to stack
            stack.append([t, i])
        
        return res