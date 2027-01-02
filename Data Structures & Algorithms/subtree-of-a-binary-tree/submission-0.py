# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return not subRoot
        
        if not subRoot:
            return False
        
        def dfs(root: TreeNode, subRoot: TreeNode):
            if root.val != subRoot.val:
                return False
                        
            left = not subRoot.left and not root.left
            if subRoot.left and root.left:
                left = dfs(root.left, subRoot.left)
            
            right = not subRoot.right and not root.right
            if subRoot.right and root.right:
                right = dfs(root.right, subRoot.right)
            
            return left and right
        
        q = deque([root])

        while q:
            node = q.popleft()
            if node.val == subRoot.val:
                if dfs(node, subRoot):
                    return True
            
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        
        return False
