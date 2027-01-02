# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: Treenode, mx: float):
            acc = 1 if node.val >= mx else 0
            
            mx = max(node.val, mx)
            left = dfs(node.left, mx) if node.left else 0
            right = dfs(node.right, mx) if node.right else 0

            return acc + left + right
        
        return dfs(root, -float('inf'))