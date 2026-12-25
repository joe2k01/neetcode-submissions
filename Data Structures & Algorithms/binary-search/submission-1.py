class Solution:
    def search(self, nums: List[int], target: int) -> int:
        N = len(nums)
        left = 0
        right = N - 1

        while left <= right:
            mid = left + (right - left) // 2

            num = nums[mid]

            if num > target:
                right = mid - 1
            elif num < target:
                left = mid + 1
            else:
                return mid
        
        return -1