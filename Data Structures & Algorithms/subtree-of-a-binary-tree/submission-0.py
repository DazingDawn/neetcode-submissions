# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def sameTree(t1, t2):
    if t1 == None and t2 == None:
        return True
    elif t1 is None or t2 is None:
        return False
    elif t1.val == t2.val:
        return sameTree(t1.left, t2.left) and sameTree(t1.right, t2.right)
    else:
        return False

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if root == None and subRoot == None:
            return True

        elif root is None or subRoot is None:
            return False
        
        if self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot):
            return True

        return sameTree(root, subRoot)












