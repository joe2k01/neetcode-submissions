# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class NodeWrapper:
    def __init__(self, node: Optional[TreeNode]):
        if node:
            self.node = node
            self.val = node.val
            self.left = node.left
            self.right = node.right
        else:
            self.node = None
            self.val = None
            self.left = None
            self.right = None
        
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p = NodeWrapper(p)
        q = NodeWrapper(q)

        if not p.node and not q.node:
            return True

        if p.val != q.val:
            return False
        
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        return left and right
        
        