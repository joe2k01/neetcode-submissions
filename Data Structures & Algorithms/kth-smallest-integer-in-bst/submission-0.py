# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from heapq import heappush, heappop

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        heap = []

        def dfs(node: Optional[TreeNode]):
            nonlocal heap

            if not node:
                return
            
            heappush(heap, node.val)
            
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        res = 0
        while k:
            res = heappop(heap)
            k -= 1
        
        return res