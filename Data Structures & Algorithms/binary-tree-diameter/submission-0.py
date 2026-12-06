# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0 # get max diameter over time

        # returns height
        def dfs(curr):
            if not curr:
                return 0
            
            # go down left and right
            left = dfs(curr.left)
            right = dfs(curr.right)

            nonlocal res
            # check if current diameter (left + right) greater than res
            res = max(res, left + right)

            # return max left and right side
            return 1 + max(left, right)
        
        dfs(root)
        return res
