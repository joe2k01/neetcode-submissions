class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        N = len(nums)

        res = set()
        for i, n in enumerate(nums):
            left = 0
            right = N - 1

            while left < right:
                if left == i:
                    left += 1
                    continue
                if right == i:
                    right -= 1
                    continue
                
                l = nums[left]
                r = nums[right]

                total = l + r + n
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    res.add(tuple(sorted([l, r, n])))
                    left += 1

        return list(res)