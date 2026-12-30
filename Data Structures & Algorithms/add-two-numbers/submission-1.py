# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        def parse(head: Optional[ListNode]) -> int:
            num = 0
            digits = 0

            node = head
            while node:
                new_digit = node.val
                new_digit *= int(10 ** digits)
                num += new_digit

                digits += 1
                node = node.next
                
            return num
        
        n1 = parse(l1)
        n2 = parse(l2)
        n3 = n1 + n2

        dummy = ListNode()
        node = dummy

        while n3:
            div = n3 // 10
            mul = div * 10

            digit = n3 - mul
            n3 = div

            next_node = ListNode(digit)
            node.next = next_node
            node = next_node
        
        return dummy.next or ListNode(0)
