class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        N = len(nums)
        ltr = [1] * N 
        rtl = [1] * N

        for i in range(1, N):
            j = i - 1
            ltr[i] *= nums[j]
            ltr[i] *= ltr[j]

            k = N - i - 1
            l = k + 1
            rtl[k] *= rtl[l]
            rtl[k] *= nums[l]
        
        res = []
        for i in range(N):
            res.append(ltr[i] * rtl[i])
        
        return res
