# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return False
        
        def dfs(node: TreeNode, mn: float = -float('inf'), mx: float = float('inf')):
            if node.val <= mn or node.val >= mx:
                return False
            
            left = dfs(node.left, mn, node.val) if node.left else True
            right = dfs(node.right, node.val, mx) if node.right else True
            
            return left and right
        
        return dfs(root)