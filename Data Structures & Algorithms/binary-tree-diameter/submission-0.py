# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        mx = 0

        def dfs(node: Optional[TreeNode], count = 0):
            nonlocal mx

            if not node:
                return count
            
            if not node.left and not node.right:
                return count + 1
            
            left = dfs(node.left)
            right = dfs(node.right)

            mx = max(mx, left + right)

            return max(left, right) + 1
        
        dfs(root)

        return mx