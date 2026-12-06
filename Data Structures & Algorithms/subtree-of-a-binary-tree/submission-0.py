class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # empty subroot = always subtree
        if not subRoot:
            return True
        
        # empty root = never subtree
        if not root:
            return False
        
        # check if roots are identical from current node, then go recursively
        if self.isSameTree(root, subRoot):
            return True
        
        # check if left root or right root is a subtree match
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def isSameTree(self, r: Optional[TreeNode], s: Optional[TreeNode]) -> bool:
        # both empty = return true
        if not r and not s:
            return True
        
        # one emtpy = return false
        if not r or not s or r.val != s.val:
            return False

        # check both subtrees
        return self.isSameTree(r.left, s.left) and self.isSameTree(r.right, s.right)