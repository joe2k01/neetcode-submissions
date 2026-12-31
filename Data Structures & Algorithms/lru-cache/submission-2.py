from heapq import heapify, heappush, heappop

class ListNode:
    def __init__(self, key: int, val: int):
        self.next = None
        self.prev = None
        self.val = val
        self.key = key
    
    def __str__(self):
        return f"ListNode {{ key: {self.key}, val: {self.val} }}"

class DLL:
    def __init__(self):
        self.head = ListNode(0, 0)
        self.tail = ListNode(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head
    
    def __str__(self):
        node = self.head.next

        res = "DLL:"
        while node != self.tail:
            res += f" ({node}) ->"
            node = node.next

        return res if len(res) == 4 else res[:-2].strip()
    
    def push(self, node: ListNode):
        prev = self.tail.prev
        prev.next = node

        node.prev = prev
        node.next = self.tail

        self.tail.prev = node
    
    def pop(self) -> ListNode | None:
        node = self.head.next

        if node == self.tail:
            return
        
        nxt = node.next
        self.head.next = nxt
        nxt.prev = self.head

        return node
    
    def remove(self, node):
        prev, nxt = node.prev, node.next

        if nxt:
            nxt.prev = prev
        if prev:
            prev.next = nxt


class LRUCache:

    def __init__(self, capacity: int):
        self.m = {}
        self.ll = DLL()
        self.cap = capacity

    def get(self, key: int) -> int:
        node = self.m.get(key, None)

        if not node:
            return -1
        
        self.ll.remove(node)
        self.ll.push(node)

        return node.val


    def put(self, key: int, value: int) -> None:
        node = self.m.get(key, ListNode(key, value))
        node.val = value
        
        self.ll.remove(node)
        self.ll.push(node)

        self.m[key] = node

        if len(self.m) > self.cap:
            node = self.ll.pop()
            self.m.pop(node.key)