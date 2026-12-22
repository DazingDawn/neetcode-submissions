# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(r, minVal, maxVal):
            if r is None:
                return True
            elif minVal >= r.val or maxVal <= r.val:
                return False
            else:
                return dfs(r.left, minVal, min(maxVal, r.val)) and dfs(r.right, max(minVal, r.val), maxVal)
        
        #root node dont needa be less or greater than anything
        return dfs(root, float('-inf'), float('inf'))