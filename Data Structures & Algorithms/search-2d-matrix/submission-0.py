class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = -1

        top = 0
        bottom = len(matrix) - 1

        while top <= bottom:
            mid = top + (bottom - top) // 2

            mid_row = matrix[mid]
            if mid_row[0] > target:
                bottom = mid - 1
            elif mid_row[-1] < target:
                top = mid + 1
            else:
                row = mid
                break
        
        if row == -1:
            return False
        
        left = 0
        right = len(matrix[0]) - 1

        while left <= right:
            mid = left + (right - left) // 2

            num = matrix[row][mid]
            if num > target:
                right = mid - 1
            elif num < target:
                left = mid + 1
            else:
                return True
        
        return False