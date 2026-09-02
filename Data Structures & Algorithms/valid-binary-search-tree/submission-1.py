# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def BST(root, minimum, maximum):

            if root is None:
                return True

            if not (minimum <  root.val <  maximum):
                return False
            
            return BST(root.left, minimum, root.val) and BST(root.right, root.val, maximum)

        
        return BST(root, float('-inf'), float('inf'))
        