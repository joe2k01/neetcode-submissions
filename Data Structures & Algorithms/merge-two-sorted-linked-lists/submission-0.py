# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        left = list1
        right = list2

        dummy = ListNode()
        node = dummy

        while left or right:
            l = left.val if left else float("infinity")
            r = right.val if right else float("infinity")

            if l < r:
                node.next = left
                left = left.next
            else:
                node.next = right
                right = right.next

            node = node.next
            node.next = None
        
        return dummy.next