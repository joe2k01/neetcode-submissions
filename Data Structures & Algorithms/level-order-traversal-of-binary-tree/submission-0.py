# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        q = deque([root])
        res = []
        while q:
            pending = deque([])
            this_level = []
            
            while q:
                node = q.popleft()
                this_level.append(node.val)

                if node.left:
                    pending.append(node.left)
                if node.right:
                    pending.append(node.right)
            
            q = pending
            res.append(this_level)
        
        return res
