# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        node = dummy
        carry = 0

        while l1 or l2:
            d = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            if d >= 10:
                carry = 1
                d -= (d // 10) * 10
            else:
                carry = 0
            
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

            new_node = ListNode(d)
            node.next = new_node
            node = node.next
        
        if carry > 0:
            new_node = ListNode(1)
            node.next = new_node
        
        return dummy.next or ListNode(0)