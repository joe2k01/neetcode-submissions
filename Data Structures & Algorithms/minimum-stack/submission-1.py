from heapq import heappush, heappop, heapify

class MinStack:

    def __init__(self):
        self.arr = []
        self.h = []

    def push(self, val: int) -> None:
        self.arr.append(val)
        heappush(self.h, val)

    def pop(self) -> None:
        old = self.arr.pop()
        removed = []
        while self.h:
            num = heappop(self.h)
            if num == old:
                break
            removed.append(num)
        
        self.h = self.h + removed
        heapify(self.h)

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.h[0]
        
