class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        temp = []
        res = []
        total = 0

        def dfs(i, temp, total):
            # exceeds target or index exceeds length
            if i >= len(nums) or total > target:
                return
            # meets target
            if total == target:
                res.append(temp[:])
                return
            # left branch: include number
            temp.append(nums[i])
            dfs(i, temp, total + nums[i])
            # right branch: exclude number
            temp.pop()
            dfs(i+1, temp, total)
        
        dfs(0, temp, total)
        return res
        

