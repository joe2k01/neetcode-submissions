"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mappings = {}

        old_node = head
        dummy = Node(0)
        new_node = dummy

        while old_node:
            node = Node(old_node.val)
            new_node.next = node
            mappings[old_node] = node

            new_node = new_node.next
            old_node = old_node.next
        
        old_node = head
        while old_node:
            if old_node.random:
                mappings[old_node].random = mappings[old_node.random]
            
            old_node = old_node.next
        
        return dummy.next
