# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from heapq import heappush, heappop

class SmartNode:
    def __init__(self, node: ListNode):
        self.node = node
    
    def val(self):
        return self.node.val
    
    def __lt__(self, other):
        if not isinstance(other, self.__class__):
            return False
        
        return self.val() < other.val()

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        dummy = ListNode()
        node = dummy

        h = []

        for l in lists:
            if l is not None:
                heappush(h, SmartNode(l))
            
        while h:
            head = heappop(h)
            head_node = head.node
            if head_node.next:
                heappush(h, SmartNode(head_node.next))
            
            node.next = head_node
            head_node.next = None
            node = node.next

        return dummy.next