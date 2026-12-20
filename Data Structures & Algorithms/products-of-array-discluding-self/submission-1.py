class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        ltr = [1] * N 
        rtl = [1] * N

        for i in range(1, N):
            j = i - 1
            ltr[i] *= nums[j]
            ltr[i] *= ltr[j]

        for i in range(N - 2, -1, -1):
            j = i + 1
            rtl[i] *= rtl[j]
            rtl[i] *= nums[j]
        
        res = []
        for i in range(N):
            res.append(ltr[i] * rtl[i])
        
        return res
