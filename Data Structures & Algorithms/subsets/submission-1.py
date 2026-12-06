class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        temp = []
        res = []
        def dfs(self, i):
            # return appended array at max index
            if i >= len(nums):
                res.append(temp.copy())
                return
            # Left branch: Add elements until end of elements
            temp.append(nums[i])
            dfs(self, i + 1)

            # Right branch: Pop element and continue with next element 
            temp.pop()
            dfs(self, i + 1)

        dfs(self, 0)
        return res
