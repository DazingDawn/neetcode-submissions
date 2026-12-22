# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root == None:
            return root
        
        rightInverted = self.invertTree(root.right)
        leftInverted = self.invertTree(root.left)

        result = TreeNode(root.val, rightInverted, leftInverted)
        return result
        