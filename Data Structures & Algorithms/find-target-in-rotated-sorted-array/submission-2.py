class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = l + (r - l) // 2

            if nums[m] < nums[r]:
                r = m
            else:
                l = m + 1
        
        pivot = l
        l = 0
        r = len(nums) - 1

        if target >= nums[pivot] and target <= nums[r]:
            l = pivot
        else:
            r = pivot - 1
        
        while l <= r:
            m = l + (r - l) // 2

            num = nums[m]
            if num > target:
                r = m - 1
            elif num < target:
                l = m + 1
            else:
                return m
        
        return -1