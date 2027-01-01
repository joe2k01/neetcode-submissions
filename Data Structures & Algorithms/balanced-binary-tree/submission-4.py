# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_balanced = True

        def dfs(node: Optional[TreeNode]):
            nonlocal is_balanced
            
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            is_balanced &= abs(right - left) <= 1
            return 1 + max(left, right)


        dfs(root)
        return is_balanced