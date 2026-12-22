class Solution:
    def maxArea(self, heights: List[int]) -> int:
        H = len(heights)
        left = 0
        right = H - 1

        area = 0
        def max_area():
            l, r = heights[left], heights[right]
            new_area = (right - left) * min(l, r)

            return l, r, max(area, new_area)

        while left < right:
            l, r, area = max_area()

            if l > r:
                right -= 1
            else:
                left += 1
        
        return area
