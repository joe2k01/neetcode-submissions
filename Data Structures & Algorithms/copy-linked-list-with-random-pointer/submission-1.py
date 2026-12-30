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
        mappings = defaultdict(lambda: Node(0))
        mappings[None] = None

        node = head

        while node:
            mappings[node].val = node.val
            mappings[node].next = mappings[node.next]
            mappings[node].random = mappings[node.random]

            node = node.next
        
        return mappings[head]
