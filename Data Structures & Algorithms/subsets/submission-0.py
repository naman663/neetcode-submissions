class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        nums_length = len(nums)
        res, temp = [], []

        def backtrack(i):
            # end of list, append residual vals
            # exit function
            if i == nums_length:
                res.append(temp[:])
                return
            
            # dont add value, go all the way LEFT
            backtrack(i+1)

            # add value
            temp.append(nums[i])
            backtrack(i+1)
            temp.pop()
        
        # start from beginning
        backtrack(0)
        return res