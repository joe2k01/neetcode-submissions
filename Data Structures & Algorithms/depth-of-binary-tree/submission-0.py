# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node: Optional[TreeNode], count: int = 0):
            if not node:
                return count
            
            next_count = count + 1
            left = dfs(node.left, next_count)
            right = dfs(node.right, next_count)

            return max(left, right)
        
        return dfs(root, 0)