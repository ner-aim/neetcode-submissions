# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        result = [0]
        def dfs(root):
            nonlocal count, result
            if root is None:
                return

            dfs(root.left)
            if count == k:
                return
            count += 1
            

            if count == k:
                result[0] = root.val

            dfs(root.right)
        
        ct = dfs(root)

        return result[0]
        