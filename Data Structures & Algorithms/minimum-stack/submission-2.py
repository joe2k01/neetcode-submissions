from heapq import heappush, heappop, heapify

class MinStack:

    def __init__(self):
        self.stack = []
        self.min = float("inf")

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.min = val
        else:
            self.stack.append(val - self.min)
            self.min = min(self.min, val)

    def pop(self) -> None:
        if not self.stack:
            return
        
        val = self.stack.pop()
        if val < 0:
            self.min = self.min - val

    def top(self) -> int:
        top = self.stack[-1]
        if top > 0:
            return self.min + top
        
        return self.min

    def getMin(self) -> int:
        return self.min
        
