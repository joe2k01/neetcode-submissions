class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        pos_stack = []

        area = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1] > h:
                idx = pos_stack.pop()
                height = stack.pop()
                area = max(area, height * (i - idx))
                start = idx
            
            stack.append(h)
            pos_stack.append(start)
        
        for i, h in zip(pos_stack, stack):
            area = max(area, h * (len(heights) - i))

        return area
        