class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        
        res = [1] * N
        ltr = 1
        rtl = 1

        for i in range(N):
            res[i] = ltr
            ltr *= nums[i]
        
        for i in range(N - 1, -1, -1):
            res[i] *= rtl
            rtl *= nums[i]
        
        return res
